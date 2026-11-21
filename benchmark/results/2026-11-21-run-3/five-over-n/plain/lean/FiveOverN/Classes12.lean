import FiveOverN.Key

namespace FiveOverN

theorem mod_495690_128701 (n : Nat) (hn : 2 ≤ n) (h : n % 495690 = 128701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 495690 * t + 128701 := ⟨n / 495690, by omega⟩
  exact keyI _ (389 * t + 101) 1066 (1 * t + 3) 93 389 (by omega) (by omega) (by omega)

theorem mod_495690_495301 (n : Nat) (hn : 2 ≤ n) (h : n % 495690 = 495301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 495690 * t + 495301 := ⟨n / 495690, by omega⟩
  exact keyI _ (1358369 * t + 1357303) 1066 (1 * t + 1) 93 1358369 (by omega) (by omega) (by omega)

theorem mod_496650_445201 (n : Nat) (hn : 2 ≤ n) (h : n % 496650 = 445201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 496650 * t + 445201 := ⟨n / 496650, by omega⟩
  exact key _ (99330 * t + 89225) 924 (248325 * t * t + 445663 * t + 199955) 5 ((462 * t + 415) * (496650 * t + 445201)) ((496650 * t + 445201) * (19866 * t + 17845)) 215
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_500610_472861 (n : Nat) (hn : 2 ≤ n) (h : n % 500610 = 472861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 500610 * t + 472861 := ⟨n / 500610, by omega⟩
  exact keyI _ (2219 * t + 2096) 123 (1 * t + 1) 814 2219 (by omega) (by omega) (by omega)

theorem mod_501270_499801 (n : Nat) (hn : 2 ≤ n) (h : n % 501270 = 499801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 501270 * t + 499801 := ⟨n / 501270, by omega⟩
  exact key _ (100254 * t + 100068) 539 (1 * t + 1) 1 (539 * t + 538) ((501270 * t + 499801) * (100254 * t + 100068)) (186 * (501270 * t + 499801))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_506660_259841 (n : Nat) (hn : 2 ≤ n) (h : n % 506660 = 259841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 506660 * t + 259841 := ⟨n / 506660, by omega⟩
  exact key _ (101332 * t + 52076) 539 (176720 * t + 90631) 1 (188 * (506660 * t + 259841)) ((506660 * t + 259841) * (101332 * t + 52076)) (539 * t + 277)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_506660_404601 (n : Nat) (hn : 2 ≤ n) (h : n % 506660 = 404601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 506660 * t + 404601 := ⟨n / 506660, by omega⟩
  exact key _ (101332 * t + 81028) 539 (940 * t + 751) (1 * (506660 * t + 404601)) 188 (101332 * t + 81028) ((506660 * t + 404601) * (539 * t + 431))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_509675_352471 (n : Nat) (hn : 2 ≤ n) (h : n % 509675 = 352471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 509675 * t + 352471 := ⟨n / 509675, by omega⟩
  exact keyI _ (17394 * t + 12029) 5365 (1 * t + 1) 19 17394 (by omega) (by omega) (by omega)

theorem mod_509675_492281 (n : Nat) (hn : 2 ≤ n) (h : n % 509675 = 492281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 509675 * t + 492281 := ⟨n / 509675, by omega⟩
  exact keyI _ (157204 * t + 151839) 5365 (1 * t + 1) 19 157204 (by omega) (by omega) (by omega)

theorem mod_512430_58321 (n : Nat) (hn : 2 ≤ n) (h : n % 512430 = 58321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 512430 * t + 58321 := ⟨n / 512430, by omega⟩
  exact key _ (102486 * t + 11687) 114 (1 * t + 8) 899 (114 * t + 13) ((512430 * t + 58321) * (114 * t + 13)) (899 * (512430 * t + 58321))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_512430_506941 (n : Nat) (hn : 2 ≤ n) (h : n % 512430 = 506941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 512430 * t + 506941 := ⟨n / 512430, by omega⟩
  exact key _ (102486 * t + 102467) 5394 (1 * t + 1) 1 (5394 * t + 5393) ((512430 * t + 506941) * (102486 * t + 102467)) (19 * (512430 * t + 506941))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_513240_409501 (n : Nat) (hn : 2 ≤ n) (h : n % 513240 = 409501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 513240 * t + 409501 := ⟨n / 513240, by omega⟩
  exact key _ (102648 * t + 81921) 104 (4870845 * t + 3886322) 1 (987 * (513240 * t + 409501)) ((513240 * t + 409501) * (102648 * t + 81921)) (104 * t + 83)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_513475_439396 (n : Nat) (hn : 2 ≤ n) (h : n % 513475 = 439396) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 513475 * t + 439396 := ⟨n / 513475, by omega⟩
  exact keyI _ (1719 * t + 1471) 5405 (1 * t + 4) 19 1719 (by omega) (by omega) (by omega)

theorem mod_514140_285121 (n : Nat) (hn : 2 ≤ n) (h : n % 514140 = 285121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 514140 * t + 285121 := ⟨n / 514140, by omega⟩
  exact key _ (102828 * t + 57057) 164 (178695 * t + 99097) 11 (57 * (514140 * t + 285121)) ((514140 * t + 285121) * (9348 * t + 5187)) (1804 * t + 1001)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_516150_404281 (n : Nat) (hn : 2 ≤ n) (h : n % 516150 = 404281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 516150 * t + 404281 := ⟨n / 516150, by omega⟩
  exact key _ (103230 * t + 81315) 2294 (516150 * t * t + 810856 * t + 318455) 3 ((2294 * t + 1807) * (516150 * t + 404281)) ((516150 * t + 404281) * (34410 * t + 27105)) 45
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_517940_412101 (n : Nat) (hn : 2 ≤ n) (h : n % 517940 = 412101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 517940 * t + 412101 := ⟨n / 517940, by omega⟩
  exact key _ (103588 * t + 82861) 2204 (235 * t + 187) 47 (1 * (517940 * t + 412101)) ((517940 * t + 412101) * (2204 * t + 1763)) (103588 * t + 82861)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_517940_511281 (n : Nat) (hn : 2 ≤ n) (h : n % 517940 = 511281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 517940 * t + 511281 := ⟨n / 517940, by omega⟩
  exact keyI _ (424059 * t + 418607) 5452 (1 * t + 1) 19 424059 (by omega) (by omega) (by omega)

theorem mod_518650_499101 (n : Nat) (hn : 2 ≤ n) (h : n % 518650 = 499101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 518650 * t + 499101 := ⟨n / 518650, by omega⟩
  exact keyI _ (3449 * t + 3319) 51865 (1 * t + 16) 2 3449 (by omega) (by omega) (by omega)

theorem mod_518650_515201 (n : Nat) (hn : 2 ≤ n) (h : n % 518650 = 515201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 518650 * t + 515201 := ⟨n / 518650, by omega⟩
  exact keyI _ (7799299 * t + 7747434) 51865 (1 * t + 1) 2 7799299 (by omega) (by omega) (by omega)

theorem mod_525460_436541 (n : Nat) (hn : 2 ≤ n) (h : n % 525460 = 436541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 525460 * t + 436541 := ⟨n / 525460, by omega⟩
  exact key _ (105092 * t + 87420) 559 (1 * t + 1) 94 (559 * t + 465) ((525460 * t + 436541) * (1118 * t + 930)) (188 * (525460 * t + 436541))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_530950_493781 (n : Nat) (hn : 2 ≤ n) (h : n % 530950 = 493781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 530950 * t + 493781 := ⟨n / 530950, by omega⟩
  exact key _ (106190 * t + 100880) 10619 (100 * t + 93) 5 (2 * (530950 * t + 493781)) ((530950 * t + 493781) * (21238 * t + 20176)) (53095 * t + 50440)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_535050_183781 (n : Nat) (hn : 2 ≤ n) (h : n % 535050 = 183781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 535050 * t + 183781 := ⟨n / 535050, by omega⟩
  exact key _ (107010 * t + 36830) 369 (84100 * t + 28887) 5 (58 * (535050 * t + 183781)) ((535050 * t + 183781) * (21402 * t + 7366)) (1845 * t + 635)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_539090_324071 (n : Nat) (hn : 2 ≤ n) (h : n % 539090 = 324071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 539090 * t + 324071 := ⟨n / 539090, by omega⟩
  exact key _ (107818 * t + 65162) 1739 (9610 * t + 5777) 2 (31 * (539090 * t + 324071)) ((539090 * t + 324071) * (53909 * t + 32581)) (3478 * t + 2102)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_539090_383901 (n : Nat) (hn : 2 ≤ n) (h : n % 539090 = 383901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 539090 * t + 383901 := ⟨n / 539090, by omega⟩
  exact key _ (107818 * t + 77128) 1739 (539090 * t * t + 769541 * t + 274625) 31 ((1739 * t + 1244) * (539090 * t + 383901)) ((539090 * t + 383901) * (3478 * t + 2488)) 62
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_539400_342901 (n : Nat) (hn : 2 ≤ n) (h : n % 539400 = 342901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 539400 * t + 342901 := ⟨n / 539400, by omega⟩
  exact key _ (107880 * t + 68760) 899 (24000 * t + 15257) 3 (40 * (539400 * t + 342901)) ((539400 * t + 342901) * (35960 * t + 22920)) (2697 * t + 1719)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_539400_526501 (n : Nat) (hn : 2 ≤ n) (h : n % 539400 = 526501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 539400 * t + 526501 := ⟨n / 539400, by omega⟩
  exact key _ (107880 * t + 105480) 899 (1800 * t + 1757) 40 (3 * (539400 * t + 526501)) ((539400 * t + 526501) * (2697 * t + 2637)) (35960 * t + 35160)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_544825_209476 (n : Nat) (hn : 2 ≤ n) (h : n % 544825 = 209476) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 544825 * t + 209476 := ⟨n / 544825, by omega⟩
  exact keyI _ (67449 * t + 25933) 108965 (1 * t + 2) 1 67449 (by omega) (by omega) (by omega)

theorem mod_544825_477376 (n : Nat) (hn : 2 ≤ n) (h : n % 544825 = 477376) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 544825 * t + 477376 := ⟨n / 544825, by omega⟩
  exact keyI _ (880174 * t + 771209) 108965 (1 * t + 1) 1 880174 (by omega) (by omega) (by omega)

theorem mod_545490_526861 (n : Nat) (hn : 2 ≤ n) (h : n % 545490 = 526861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 545490 * t + 526861 := ⟨n / 545490, by omega⟩
  exact keyI _ (55079 * t + 53198) 1881 (1 * t + 1) 58 55079 (by omega) (by omega) (by omega)

theorem mod_549195_482401 (n : Nat) (hn : 2 ≤ n) (h : n % 549195 = 482401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 549195 * t + 482401 := ⟨n / 549195, by omega⟩
  exact keyI _ (74 * t + 65) 5781 (1 * t + 79) 19 74 (by omega) (by omega) (by omega)

theorem mod_549195_549121 (n : Nat) (hn : 2 ≤ n) (h : n % 549195 = 549121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 549195 * t + 549121 := ⟨n / 549195, by omega⟩
  exact keyI _ (42904004 * t + 42898223) 5781 (1 * t + 1) 19 42904004 (by omega) (by omega) (by omega)

theorem mod_555775_275951 (n : Nat) (hn : 2 ≤ n) (h : n % 555775 = 275951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 555775 * t + 275951 := ⟨n / 555775, by omega⟩
  exact keyI _ (574 * t + 285) 2585 (1 * t + 5) 43 574 (by omega) (by omega) (by omega)

theorem mod_555775_555201 (n : Nat) (hn : 2 ≤ n) (h : n % 555775 = 555201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 555775 * t + 555201 := ⟨n / 555775, by omega⟩
  exact keyI _ (2502924 * t + 2500339) 2585 (1 * t + 1) 43 2502924 (by omega) (by omega) (by omega)

theorem mod_566370_277831 (n : Nat) (hn : 2 ≤ n) (h : n % 566370 = 277831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 566370 * t + 277831 := ⟨n / 566370, by omega⟩
  exact key _ (113274 * t + 55622) 279 (566370 * t * t + 555941 * t + 136426) 7 ((279 * t + 137) * (566370 * t + 277831)) ((566370 * t + 277831) * (16182 * t + 7946)) 406
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_573870_347731 (n : Nat) (hn : 2 ≤ n) (h : n % 573870 = 347731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 573870 * t + 347731 := ⟨n / 573870, by omega⟩
  exact key _ (114774 * t + 69894) 1739 (573870 * t * t + 697201 * t + 211758) 33 ((1739 * t + 1059) * (573870 * t + 347731)) ((573870 * t + 347731) * (3478 * t + 2118)) 66
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_573870_408781 (n : Nat) (hn : 2 ≤ n) (h : n % 573870 = 408781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 573870 * t + 408781 := ⟨n / 573870, by omega⟩
  exact key _ (114774 * t + 82104) 1739 (573870 * t * t + 819301 * t + 292423) 33 ((1739 * t + 1244) * (573870 * t + 408781)) ((573870 * t + 408781) * (3478 * t + 2488)) 66
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_573870_540571 (n : Nat) (hn : 2 ≤ n) (h : n % 573870 = 540571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 573870 * t + 540571 := ⟨n / 573870, by omega⟩
  exact keyI _ (89909 * t + 84692) 5217 (1 * t + 1) 22 89909 (by omega) (by omega) (by omega)

theorem mod_582610_190261 (n : Nat) (hn : 2 ≤ n) (h : n % 582610 = 190261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 582610 * t + 190261 := ⟨n / 582610, by omega⟩
  exact key _ (116522 * t + 38454) 2009 (582610 * t * t + 382531 * t + 62789) 58 ((2009 * t + 663) * (582610 * t + 190261)) ((582610 * t + 190261) * (2009 * t + 663)) 58
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_582659_545308 (n : Nat) (hn : 2 ≤ n) (h : n % 582659 = 545308) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 582659 * t + 545308 := ⟨n / 582659, by omega⟩
  exact keyII _ (78 * t + 73) 83 78 18 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_584350_352951 (n : Nat) (hn : 2 ≤ n) (h : n % 584350 = 352951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 584350 * t + 352951 := ⟨n / 584350, by omega⟩
  exact keyI _ 62 1885 3 (649 * t + 392) 649 (by omega) (by omega) (by omega)

theorem mod_584970_132601 (n : Nat) (hn : 2 ≤ n) (h : n % 584970 = 132601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 584970 * t + 132601 := ⟨n / 584970, by omega⟩
  exact key _ (116994 * t + 26979) 2294 (584970 * t * t + 267496 * t + 30578) 3 ((2294 * t + 529) * (584970 * t + 132601)) ((584970 * t + 132601) * (38998 * t + 8993)) 51
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_584970_259081 (n : Nat) (hn : 2 ≤ n) (h : n % 584970 = 259081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 584970 * t + 259081 := ⟨n / 584970, by omega⟩
  exact key _ (116994 * t + 52275) 2294 (584970 * t * t + 520456 * t + 115762) 3 ((2294 * t + 1025) * (584970 * t + 259081)) ((584970 * t + 259081) * (38998 * t + 17425)) 51
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_588555_79381 (n : Nat) (hn : 2 ≤ n) (h : n % 588555 = 79381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 588555 * t + 79381 := ⟨n / 588555, by omega⟩
  exact key _ (117711 * t + 15950) 369 (1 * t + 1) 319 (369 * t + 50) ((588555 * t + 79381) * (369 * t + 50)) (319 * (588555 * t + 79381))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_589380_284641 (n : Nat) (hn : 2 ≤ n) (h : n % 589380 = 284641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 589380 * t + 284641 := ⟨n / 589380, by omega⟩
  exact key _ (117876 * t + 57464) 2679 (880 * t + 425) 11 (4 * (589380 * t + 284641)) ((589380 * t + 284641) * (10716 * t + 5224)) (29469 * t + 14366)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_589380_288601 (n : Nat) (hn : 2 ≤ n) (h : n % 589380 = 288601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 589380 * t + 288601 := ⟨n / 589380, by omega⟩
  exact key _ (117876 * t + 58256) 2679 (2420 * t + 1185) 4 (11 * (589380 * t + 288601)) ((589380 * t + 288601) * (29469 * t + 14564)) (10716 * t + 5296)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_597370_416661 (n : Nat) (hn : 2 ≤ n) (h : n % 597370 = 416661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 597370 * t + 416661 := ⟨n / 597370, by omega⟩
  exact key _ (119474 * t + 84103) 3854 (597370 * t * t + 837176 * t + 293306) 31 ((3854 * t + 2713) * (597370 * t + 416661)) ((597370 * t + 416661) * (3854 * t + 2713)) 31
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_597370_451021 (n : Nat) (hn : 2 ≤ n) (h : n % 597370 = 451021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 597370 * t + 451021 := ⟨n / 597370, by omega⟩
  exact keyI _ (449 * t + 339) 1457 (1 * t + 4) 82 449 (by omega) (by omega) (by omega)

theorem mod_597370_593161 (n : Nat) (hn : 2 ≤ n) (h : n % 597370 = 593161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 597370 * t + 593161 := ⟨n / 597370, by omega⟩
  exact keyI _ (5819 * t + 5778) 41 (1 * t + 1) 2914 5819 (by omega) (by omega) (by omega)

theorem mod_597370_596921 (n : Nat) (hn : 2 ≤ n) (h : n % 597370 = 596921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 597370 * t + 596921 := ⟨n / 597370, by omega⟩
  exact keyI _ (1938459 * t + 1937002) 1457 (1 * t + 1) 82 1938459 (by omega) (by omega) (by omega)

theorem mod_597550_577151 (n : Nat) (hn : 2 ≤ n) (h : n % 597550 = 577151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 597550 * t + 577151 := ⟨n / 597550, by omega⟩
  exact keyI _ (1699 * t + 1641) 11951 (1 * t + 8) 10 1699 (by omega) (by omega) (by omega)

theorem mod_597550_595851 (n : Nat) (hn : 2 ≤ n) (h : n % 597550 = 595851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 597550 * t + 595851 := ⟨n / 597550, by omega⟩
  exact keyI _ (4203249 * t + 4191298) 11951 (1 * t + 1) 10 4203249 (by omega) (by omega) (by omega)

theorem mod_598290_498961 (n : Nat) (hn : 2 ≤ n) (h : n % 598290 = 498961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 598290 * t + 498961 := ⟨n / 598290, by omega⟩
  exact key _ (119658 * t + 99900) 539 (82140 * t + 68503) 3 (74 * (598290 * t + 498961)) ((598290 * t + 498961) * (39886 * t + 33300)) (1617 * t + 1350)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_598290_584431 (n : Nat) (hn : 2 ≤ n) (h : n % 598290 = 584431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 598290 * t + 584431 := ⟨n / 598290, by omega⟩
  exact key _ (119658 * t + 116994) 539 (3330 * t + 3253) 74 (3 * (598290 * t + 584431)) ((598290 * t + 584431) * (1617 * t + 1581)) (39886 * t + 38998)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_599720_373361 (n : Nat) (hn : 2 ≤ n) (h : n % 599720 = 373361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 599720 * t + 373361 := ⟨n / 599720, by omega⟩
  exact keyI _ (5479 * t + 3411) 2068 (1 * t + 1) 58 5479 (by omega) (by omega) (by omega)

theorem mod_599720_594241 (n : Nat) (hn : 2 ≤ n) (h : n % 599720 = 594241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 599720 * t + 594241 := ⟨n / 599720, by omega⟩
  exact keyI _ (226359 * t + 224291) 2068 (1 * t + 1) 58 226359 (by omega) (by omega) (by omega)

theorem mod_602910_140491 (n : Nat) (hn : 2 ≤ n) (h : n % 602910 = 140491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 602910 * t + 140491 := ⟨n / 602910, by omega⟩
  exact key _ (120582 * t + 28217) 594 (29435 * t + 6859) 7 (29 * (602910 * t + 140491)) ((602910 * t + 140491) * (17226 * t + 4031)) (4158 * t + 973)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_602910_341461 (n : Nat) (hn : 2 ≤ n) (h : n % 602910 = 341461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 602910 * t + 341461 := ⟨n / 602910, by omega⟩
  exact key _ (120582 * t + 68411) 594 (7105 * t + 4024) 29 (7 * (602910 * t + 341461)) ((602910 * t + 341461) * (4158 * t + 2359)) (17226 * t + 9773)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_607005_465886 (n : Nat) (hn : 2 ≤ n) (h : n % 607005 = 465886) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 607005 * t + 465886 := ⟨n / 607005, by omega⟩
  exact keyI _ (314 * t + 241) 17343 (1 * t + 56) 7 314 (by omega) (by omega) (by omega)

theorem mod_607005_606691 (n : Nat) (hn : 2 ≤ n) (h : n % 607005 = 606691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 607005 * t + 606691 := ⟨n / 607005, by omega⟩
  exact keyI _ (33526394 * t + 33509051) 17343 (1 * t + 1) 7 33526394 (by omega) (by omega) (by omega)

theorem mod_611610_245491 (n : Nat) (hn : 2 ≤ n) (h : n % 611610 = 245491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 611610 * t + 245491 := ⟨n / 611610, by omega⟩
  exact key _ (122322 * t + 49742) 3219 (3610 * t + 1449) 2 (19 * (611610 * t + 245491)) ((611610 * t + 245491) * (61161 * t + 24871)) (6438 * t + 2618)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_611610_577801 (n : Nat) (hn : 2 ≤ n) (h : n % 611610 = 577801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 611610 * t + 577801 := ⟨n / 611610, by omega⟩
  exact key _ (122322 * t + 116204) 3219 (380 * t + 359) 19 (2 * (611610 * t + 577801)) ((611610 * t + 577801) * (6438 * t + 6116)) (61161 * t + 58102)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_620490_336571 (n : Nat) (hn : 2 ≤ n) (h : n % 620490 = 336571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 620490 * t + 336571 := ⟨n / 620490, by omega⟩
  exact key _ (124098 * t + 67340) 129 (620490 * t * t + 673271 * t + 182636) 74 ((129 * t + 70) * (620490 * t + 336571)) ((620490 * t + 336571) * (1677 * t + 910)) 962
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_620494_619529 (n : Nat) (hn : 2 ≤ n) (h : n % 620494 = 619529) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 620494 * t + 619529 := ⟨n / 620494, by omega⟩
  exact keyII _ (643 * t + 642) 1 643 193 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_620494_619851 (n : Nat) (hn : 2 ≤ n) (h : n % 620494 = 619851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 620494 * t + 619851 := ⟨n / 620494, by omega⟩
  exact keyII _ (1 * t + 1) 643 1 193 (1 * t + 644) (by omega) (by omega) (by omega)

theorem mod_622790_102551 (n : Nat) (hn : 2 ≤ n) (h : n % 622790 = 102551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 622790 * t + 102551 := ⟨n / 622790, by omega⟩
  exact keyI _ 41 3038 1 (3079 * t + 507) 3079 (by omega) (by omega) (by omega)

theorem mod_623070_584641 (n : Nat) (hn : 2 ≤ n) (h : n % 623070 = 584641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 623070 * t + 584641 := ⟨n / 623070, by omega⟩
  exact key _ (124614 * t + 117218) 1449 (1 * t + 1) 86 (1449 * t + 1363) ((623070 * t + 584641) * (1449 * t + 1363)) (86 * (623070 * t + 584641))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_626040_325261 (n : Nat) (hn : 2 ≤ n) (h : n % 626040 = 325261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 626040 * t + 325261 := ⟨n / 626040, by omega⟩
  exact keyI _ (179 * t + 93) 444 (1 * t + 3) 282 179 (by omega) (by omega) (by omega)

theorem mod_626275_563551 (n : Nat) (hn : 2 ≤ n) (h : n % 626275 = 563551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 626275 * t + 563551 := ⟨n / 626275, by omega⟩
  exact keyI _ (649 * t + 584) 65 (1 * t + 1) 1927 649 (by omega) (by omega) (by omega)

theorem mod_626275_625626 (n : Nat) (hn : 2 ≤ n) (h : n % 626275 = 625626) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 626275 * t + 625626 := ⟨n / 626275, by omega⟩
  exact keyI _ (62724 * t + 62659) 65 (1 * t + 1) 1927 62724 (by omega) (by omega) (by omega)

theorem mod_626510_623381 (n : Nat) (hn : 2 ≤ n) (h : n % 626510 = 623381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 626510 * t + 623381 := ⟨n / 626510, by omega⟩
  exact key _ (125302 * t + 125259) 2914 (1 * t + 1) 1 (2914 * t + 2913) ((626510 * t + 623381) * (125302 * t + 125259)) (43 * (626510 * t + 623381))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_633795_540916 (n : Nat) (hn : 2 ≤ n) (h : n % 633795 = 540916) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 633795 * t + 540916 := ⟨n / 633795, by omega⟩
  exact keyI _ (18404 * t + 15707) 2697 (1 * t + 1) 47 18404 (by omega) (by omega) (by omega)

theorem mod_633795_615391 (n : Nat) (hn : 2 ≤ n) (h : n % 633795 = 615391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 633795 * t + 615391 := ⟨n / 633795, by omega⟩
  exact keyI _ (92879 * t + 90182) 2697 (1 * t + 1) 47 92879 (by omega) (by omega) (by omega)

theorem mod_639730_394941 (n : Nat) (hn : 2 ≤ n) (h : n % 639730 = 394941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 639730 * t + 394941 := ⟨n / 639730, by omega⟩
  exact key _ (127946 * t + 79040) 259 (639730 * t * t + 790141 * t + 243979) 1 ((259 * t + 160) * (639730 * t + 394941)) ((639730 * t + 394941) * (127946 * t + 79040)) 494
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_643195_642601 (n : Nat) (hn : 2 ≤ n) (h : n % 643195 = 642601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 643195 * t + 642601 := ⟨n / 643195, by omega⟩
  exact keyI _ (174334 * t + 174173) 161 (1 * t + 1) 799 174334 (by omega) (by omega) (by omega)

theorem mod_644725_579871 (n : Nat) (hn : 2 ≤ n) (h : n % 644725 = 579871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 644725 * t + 579871 := ⟨n / 644725, by omega⟩
  exact keyI _ (169 * t + 152) 17 (1 * t + 1) 7585 169 (by omega) (by omega) (by omega)

theorem mod_644725_644556 (n : Nat) (hn : 2 ≤ n) (h : n % 644725 = 644556) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 644725 * t + 644556 := ⟨n / 644725, by omega⟩
  exact keyI _ (64854 * t + 64837) 17 (1 * t + 1) 7585 64854 (by omega) (by omega) (by omega)

theorem mod_662970_296311 (n : Nat) (hn : 2 ≤ n) (h : n % 662970 = 296311) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 662970 * t + 296311 := ⟨n / 662970, by omega⟩
  exact key _ (132594 * t + 59664) 2009 (660 * t + 295) 33 (2 * (662970 * t + 296311)) ((662970 * t + 296311) * (4018 * t + 1808)) (66297 * t + 29832)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_662970_388711 (n : Nat) (hn : 2 ≤ n) (h : n % 662970 = 388711) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 662970 * t + 388711 := ⟨n / 662970, by omega⟩
  exact key _ (132594 * t + 78144) 2009 (10890 * t + 6385) 2 (33 * (662970 * t + 388711)) ((662970 * t + 388711) * (66297 * t + 39072)) (4018 * t + 2368)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_667480_355301 (n : Nat) (hn : 2 ≤ n) (h : n % 667480 = 355301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 667480 * t + 355301 := ⟨n / 667480, by omega⟩
  exact keyI _ 41 3256 3 (1099 * t + 585) 1099 (by omega) (by omega) (by omega)

theorem mod_668360_663321 (n : Nat) (hn : 2 ≤ n) (h : n % 668360 = 663321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 668360 * t + 663321 := ⟨n / 668360, by omega⟩
  exact key _ (133672 * t + 132968) 1519 (1 * t + 1) 8 (1519 * t + 1511) ((668360 * t + 663321) * (16709 * t + 16621)) (88 * (668360 * t + 663321))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_673785_665281 (n : Nat) (hn : 2 ≤ n) (h : n % 673785 = 665281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 673785 * t + 665281 := ⟨n / 673785, by omega⟩
  exact key _ (134757 * t + 134228) 5859 (1 * t + 1) 23 (5859 * t + 5836) ((673785 * t + 665281) * (5859 * t + 5836)) (23 * (673785 * t + 665281))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_687140_52701 (n : Nat) (hn : 2 ≤ n) (h : n % 687140 = 52701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 687140 * t + 52701 := ⟨n / 687140, by omega⟩
  exact keyI _ (339 * t + 26) 4042 (1 * t + 12) 34 339 (by omega) (by omega) (by omega)

theorem mod_687140_686801 (n : Nat) (hn : 2 ≤ n) (h : n % 687140 = 686801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 687140 * t + 686801 := ⟨n / 687140, by omega⟩
  exact keyI _ (8192979 * t + 8188937) 4042 (1 * t + 1) 34 8192979 (by omega) (by omega) (by omega)

theorem mod_712990_709471 (n : Nat) (hn : 2 ≤ n) (h : n % 712990 = 709471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 712990 * t + 709471 := ⟨n / 712990, by omega⟩
  exact key _ (142598 * t + 142598) 3519 (1) 41 3478 ((712990 * t + 709471) * (3478 * t + 3478)) ((712990 * t + 709471) * (41 * t + 41))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_726110_162611 (n : Nat) (hn : 2 ≤ n) (h : n % 726110 = 162611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 726110 * t + 162611 := ⟨n / 726110, by omega⟩
  exact key _ (145222 * t + 32637) 574 (726110 * t * t + 325796 * t + 36545) 11 ((574 * t + 129) * (726110 * t + 162611)) ((726110 * t + 162611) * (13202 * t + 2967)) 253
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_726110_251161 (n : Nat) (hn : 2 ≤ n) (h : n % 726110 = 251161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 726110 * t + 251161 := ⟨n / 726110, by omega⟩
  exact key _ (145222 * t + 50347) 574 (726110 * t * t + 502896 * t + 87075) 11 ((574 * t + 199) * (726110 * t + 251161)) ((726110 * t + 251161) * (13202 * t + 4577)) 253
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_727560_723961 (n : Nat) (hn : 2 ≤ n) (h : n % 727560 = 723961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 727560 * t + 723961 := ⟨n / 727560, by omega⟩
  exact key _ (145512 * t + 145469) 3384 (1 * t + 1) 1 (3384 * t + 3383) ((727560 * t + 723961) * (145512 * t + 145469)) (43 * (727560 * t + 723961))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_730380_703081 (n : Nat) (hn : 2 ≤ n) (h : n % 730380 = 703081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 730380 * t + 703081 := ⟨n / 730380, by omega⟩
  exact keyI _ (13859 * t + 13341) 518 (1 * t + 1) 282 13859 (by omega) (by omega) (by omega)

theorem mod_730380_716521 (n : Nat) (hn : 2 ≤ n) (h : n % 730380 = 716521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 730380 * t + 716521 := ⟨n / 730380, by omega⟩
  exact keyI _ (27299 * t + 26781) 518 (1 * t + 1) 282 27299 (by omega) (by omega) (by omega)

theorem mod_732260_729601 (n : Nat) (hn : 2 ≤ n) (h : n % 732260 = 729601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 732260 * t + 729601 := ⟨n / 732260, by omega⟩
  exact key _ (146452 * t + 146076) 779 (1 * t + 1) 2 (779 * t + 777) ((732260 * t + 729601) * (73226 * t + 73038)) (188 * (732260 * t + 729601))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_735080_726921 (n : Nat) (hn : 2 ≤ n) (h : n % 735080 = 726921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 735080 * t + 726921 := ⟨n / 735080, by omega⟩
  exact key _ (147016 * t + 145544) 799 (1 * t + 1) 8 (799 * t + 791) ((735080 * t + 726921) * (18377 * t + 18193)) (184 * (735080 * t + 726921))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_737180_669041 (n : Nat) (hn : 2 ≤ n) (h : n % 737180 = 669041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 737180 * t + 669041 := ⟨n / 737180, by omega⟩
  exact key _ (147436 * t + 133988) 899 (1 * t + 1) 82 (899 * t + 817) ((737180 * t + 669041) * (1798 * t + 1634)) (164 * (737180 * t + 669041))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_737180_676701 (n : Nat) (hn : 2 ≤ n) (h : n % 737180 = 676701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 737180 * t + 676701 := ⟨n / 737180, by omega⟩
  exact keyI _ (1999 * t + 1835) 164 (1 * t + 1) 899 1999 (by omega) (by omega) (by omega)

theorem mod_737180_732281 (n : Nat) (hn : 2 ≤ n) (h : n % 737180 = 732281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 737180 * t + 732281 := ⟨n / 737180, by omega⟩
  exact keyI _ (12339 * t + 12257) 82 (1 * t + 1) 1798 12339 (by omega) (by omega) (by omega)

theorem mod_737180_735181 (n : Nat) (hn : 2 ≤ n) (h : n % 737180 = 735181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 737180 * t + 735181 := ⟨n / 737180, by omega⟩
  exact keyI _ (60479 * t + 60315) 164 (1 * t + 1) 899 60479 (by omega) (by omega) (by omega)

theorem mod_741895_728176 (n : Nat) (hn : 2 ≤ n) (h : n % 741895 = 728176) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 741895 * t + 728176 := ⟨n / 741895, by omega⟩
  exact keyI _ (4164 * t + 4087) 77 (1 * t + 1) 1927 4164 (by omega) (by omega) (by omega)

theorem mod_741895_737731 (n : Nat) (hn : 2 ≤ n) (h : n % 741895 = 737731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 741895 * t + 737731 := ⟨n / 741895, by omega⟩
  exact keyI _ (13719 * t + 13642) 77 (1 * t + 1) 1927 13719 (by omega) (by omega) (by omega)

theorem mod_743850_692731 (n : Nat) (hn : 2 ≤ n) (h : n % 743850 = 692731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 743850 * t + 692731 := ⟨n / 743850, by omega⟩
  exact keyI _ (37979 * t + 35369) 2610 (1 * t + 1) 57 37979 (by omega) (by omega) (by omega)

theorem mod_749650_23831 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 23831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 23831 := ⟨n / 749650, by omega⟩
  exact key _ (149930 * t + 4785) 94 (39875 * t + 1271) (5 * (749650 * t + 23831)) 319 (29986 * t + 957) ((749650 * t + 23831) * (470 * t + 15))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_749650_167381 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 167381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 167381 := ⟨n / 749650, by omega⟩
  exact key _ (149930 * t + 33495) 94 (438625 * t + 97936) 29 (55 * (749650 * t + 167381)) ((749650 * t + 167381) * (5170 * t + 1155)) (2726 * t + 609)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_749650_294981 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 294981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 294981 := ⟨n / 749650, by omega⟩
  exact key _ (149930 * t + 59015) 94 (1156375 * t + 455024) 11 (145 * (749650 * t + 294981)) ((749650 * t + 294981) * (13630 * t + 5365)) (1034 * t + 407)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_749650_438531 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 438531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 438531 := ⟨n / 749650, by omega⟩
  exact key _ (149930 * t + 87725) 94 (87725 * t + 51319) (11 * (749650 * t + 438531)) 145 (13630 * t + 7975) ((749650 * t + 438531) * (1034 * t + 605))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_749650_613981 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 613981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 613981 := ⟨n / 749650, by omega⟩
  exact key _ (149930 * t + 122815) 94 (749650 * t * t + 1228056 * t + 502942) 11 ((94 * t + 77) * (749650 * t + 613981)) ((749650 * t + 613981) * (13630 * t + 11165)) 1595
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_749650_661831 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 661831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 661831 := ⟨n / 749650, by omega⟩
  exact key _ (149930 * t + 132385) 94 (2544025 * t + 2246001) 5 (319 * (749650 * t + 661831)) ((749650 * t + 661831) * (29986 * t + 26477)) (470 * t + 415)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_749650_710051 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 710051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 710051 := ⟨n / 749650, by omega⟩
  exact keyI _ (549 * t + 520) 29 (1 * t + 1) 5170 549 (by omega) (by omega) (by omega)

theorem mod_749650_741581 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 741581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 741581 := ⟨n / 749650, by omega⟩
  exact key _ (149930 * t + 148335) 94 (1 * t + 1) 1 (94 * t + 93) ((749650 * t + 741581) * (149930 * t + 148335)) (1595 * (749650 * t + 741581))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_749650_749101 (n : Nat) (hn : 2 ≤ n) (h : n % 749650 = 749101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 749650 * t + 749101 := ⟨n / 749650, by omega⟩
  exact keyI _ (39599 * t + 39570) 29 (1 * t + 1) 5170 39599 (by omega) (by omega) (by omega)

theorem mod_759240_752401 (n : Nat) (hn : 2 ≤ n) (h : n % 759240 = 752401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 759240 * t + 752401 := ⟨n / 759240, by omega⟩
  exact key _ (151848 * t + 151605) 5624 (1 * t + 1) 9 (5624 * t + 5615) ((759240 * t + 752401) * (16872 * t + 16845)) (27 * (759240 * t + 752401))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_759525_123046 (n : Nat) (hn : 2 ≤ n) (h : n % 759525 = 123046) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 759525 * t + 123046 := ⟨n / 759525, by omega⟩
  exact key _ (151905 * t + 24765) 779 (63375 * t + 10267) 3 (65 * (759525 * t + 123046)) ((759525 * t + 123046) * (50635 * t + 8255)) (2337 * t + 381)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_765049_733589 (n : Nat) (hn : 2 ≤ n) (h : n % 765049 = 733589) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 765049 * t + 733589 := ⟨n / 765049, by omega⟩
  exact keyII _ (535 * t + 513) 22 535 13 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_765160_724701 (n : Nat) (hn : 2 ≤ n) (h : n % 765160 = 724701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 765160 * t + 724701 := ⟨n / 765160, by omega⟩
  exact key _ (153032 * t + 145288) 1739 (1 * t + 1) 88 (1739 * t + 1651) ((765160 * t + 724701) * (1739 * t + 1651)) (88 * (765160 * t + 724701))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_771210_668431 (n : Nat) (hn : 2 ≤ n) (h : n % 771210 = 668431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 771210 * t + 668431 := ⟨n / 771210, by omega⟩
  exact key _ (154242 * t + 133760) 369 (1 * t + 2) 418 (369 * t + 320) ((771210 * t + 668431) * (369 * t + 320)) (418 * (771210 * t + 668431))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_773140_168221 (n : Nat) (hn : 2 ≤ n) (h : n % 773140 = 168221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 773140 * t + 168221 := ⟨n / 773140, by omega⟩
  exact key _ (154628 * t + 33669) 124 (773140 * t * t + 336566 * t + 36629) 29 ((124 * t + 27) * (773140 * t + 168221)) ((773140 * t + 168221) * (5332 * t + 1161)) 1247
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_791430_354091 (n : Nat) (hn : 2 ≤ n) (h : n % 791430 = 354091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 791430 * t + 354091 := ⟨n / 791430, by omega⟩
  exact key _ (158286 * t + 71277) 2294 (791430 * t * t + 710476 * t + 159449) 3 ((2294 * t + 1033) * (791430 * t + 354091)) ((791430 * t + 354091) * (52762 * t + 23759)) 69
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_791430_788101 (n : Nat) (hn : 2 ≤ n) (h : n % 791430 = 788101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 791430 * t + 788101 := ⟨n / 791430, by omega⟩
  exact key _ (158286 * t + 158079) 2294 (1 * t + 1) 3 (2294 * t + 2291) ((791430 * t + 788101) * (52762 * t + 52693)) (69 * (791430 * t + 788101))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_808635_249826 (n : Nat) (hn : 2 ≤ n) (h : n % 808635 = 249826) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 808635 * t + 249826 := ⟨n / 808635, by omega⟩
  exact key _ (161727 * t + 50313) 1739 (1395 * t + 431) 31 (3 * (808635 * t + 249826)) ((808635 * t + 249826) * (5217 * t + 1623)) (53909 * t + 16771)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_808635_340111 (n : Nat) (hn : 2 ≤ n) (h : n % 808635 = 340111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 808635 * t + 340111 := ⟨n / 808635, by omega⟩
  exact keyI _ 37 4371 2 (2204 * t + 927) 2204 (by omega) (by omega) (by omega)

theorem mod_808635_486976 (n : Nat) (hn : 2 ≤ n) (h : n % 808635 = 486976) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 808635 * t + 486976 := ⟨n / 808635, by omega⟩
  exact key _ (161727 * t + 97743) 1739 (14415 * t + 8681) 3 (31 * (808635 * t + 486976)) ((808635 * t + 486976) * (53909 * t + 32581)) (5217 * t + 3153)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_808635_806431 (n : Nat) (hn : 2 ≤ n) (h : n % 808635 = 806431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 808635 * t + 806431 := ⟨n / 808635, by omega⟩
  exact key _ (161727 * t + 161727) 2204 (2) 37 4371 ((808635 * t + 806431) * (4371 * t + 4371)) ((808635 * t + 806431) * (37 * t + 37))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_819795_252076 (n : Nat) (hn : 2 ≤ n) (h : n % 819795 = 252076) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 819795 * t + 252076 := ⟨n / 819795, by omega⟩
  exact keyI _ (374 * t + 115) 3999 (1 * t + 11) 41 374 (by omega) (by omega) (by omega)

end FiveOverN
