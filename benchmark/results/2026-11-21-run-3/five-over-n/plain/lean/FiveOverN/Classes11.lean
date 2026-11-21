import FiveOverN.Key

namespace FiveOverN

theorem mod_302290_302101 (n : Nat) (hn : 2 ≤ n) (h : n % 302290 = 302101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 302290 * t + 302101 := ⟨n / 302290, by omega⟩
  exact keyI _ (2613449 * t + 2611815) 1634 (1 * t + 1) 37 2613449 (by omega) (by omega) (by omega)

theorem mod_305970_26251 (n : Nat) (hn : 2 ≤ n) (h : n % 305970 = 26251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 305970 * t + 26251 := ⟨n / 305970, by omega⟩
  exact keyI _ 62 987 1 (1049 * t + 90) 1049 (by omega) (by omega) (by omega)

theorem mod_305970_304921 (n : Nat) (hn : 2 ≤ n) (h : n % 305970 = 304921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 305970 * t + 304921 := ⟨n / 305970, by omega⟩
  exact key _ (61194 * t + 61194) 1049 (1) 62 987 ((305970 * t + 304921) * (987 * t + 987)) ((305970 * t + 304921) * (62 * t + 62))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_306590_169511 (n : Nat) (hn : 2 ≤ n) (h : n % 306590 = 169511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 306590 * t + 169511 := ⟨n / 306590, by omega⟩
  exact key _ (61318 * t + 34100) 989 (306590 * t * t + 340011 * t + 94268) 2 ((989 * t + 550) * (306590 * t + 169511)) ((306590 * t + 169511) * (30659 * t + 17050)) 62
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_308210_96391 (n : Nat) (hn : 2 ≤ n) (h : n % 308210 = 96391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 308210 * t + 96391 := ⟨n / 308210, by omega⟩
  exact key _ (61642 * t + 19404) 629 (24010 * t + 7509) 2 (49 * (308210 * t + 96391)) ((308210 * t + 96391) * (30821 * t + 9702)) (1258 * t + 396)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_308210_138041 (n : Nat) (hn : 2 ≤ n) (h : n % 308210 = 138041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 308210 * t + 138041 := ⟨n / 308210, by omega⟩
  exact key _ (61642 * t + 27734) 629 (980 * t + 439) 49 (2 * (308210 * t + 138041)) ((308210 * t + 138041) * (1258 * t + 566)) (30821 * t + 13867)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_310245_271636 (n : Nat) (hn : 2 ≤ n) (h : n % 310245 = 271636) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 310245 * t + 271636 := ⟨n / 310245, by omega⟩
  exact key _ (62049 * t + 54353) 129 (310245 * t * t + 543401 * t + 237945) 37 ((129 * t + 113) * (310245 * t + 271636)) ((310245 * t + 271636) * (1677 * t + 1469)) 481
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_313255_244456 (n : Nat) (hn : 2 ≤ n) (h : n % 313255 = 244456) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 313255 * t + 244456 := ⟨n / 313255, by omega⟩
  exact keyI _ (214 * t + 167) 47 (1 * t + 1) 1333 214 (by omega) (by omega) (by omega)

theorem mod_313255_313041 (n : Nat) (hn : 2 ≤ n) (h : n % 313255 = 313041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 313255 * t + 313041 := ⟨n / 313255, by omega⟩
  exact keyI _ (68799 * t + 68752) 47 (1 * t + 1) 1333 68799 (by omega) (by omega) (by omega)

theorem mod_318570_98281 (n : Nat) (hn : 2 ≤ n) (h : n % 318570 = 98281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 318570 * t + 98281 := ⟨n / 318570, by omega⟩
  exact key _ (63714 * t + 19967) 1554 (8405 * t + 2593) 1 (41 * (318570 * t + 98281)) ((318570 * t + 98281) * (63714 * t + 19967)) (1554 * t + 487)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_318570_253261 (n : Nat) (hn : 2 ≤ n) (h : n % 318570 = 253261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 318570 * t + 253261 := ⟨n / 318570, by omega⟩
  exact key _ (63714 * t + 50963) 1554 (205 * t + 163) 41 (1 * (318570 * t + 253261)) ((318570 * t + 253261) * (1554 * t + 1243)) (63714 * t + 50963)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_321030_256681 (n : Nat) (hn : 2 ≤ n) (h : n % 321030 = 256681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 321030 * t + 256681 := ⟨n / 321030, by omega⟩
  exact keyI _ 1 64206 143 (449 * t + 359) 449 (by omega) (by omega) (by omega)

theorem mod_322245_150886 (n : Nat) (hn : 2 ≤ n) (h : n % 322245 = 150886) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 322245 * t + 150886 := ⟨n / 322245, by omega⟩
  exact keyI _ (1574 * t + 737) 837 (1 * t + 1) 77 1574 (by omega) (by omega) (by omega)

theorem mod_322245_320671 (n : Nat) (hn : 2 ≤ n) (h : n % 322245 = 320671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 322245 * t + 320671 := ⟨n / 322245, by omega⟩
  exact keyI _ (171359 * t + 170522) 837 (1 * t + 1) 77 171359 (by omega) (by omega) (by omega)

theorem mod_323640_88741 (n : Nat) (hn : 2 ≤ n) (h : n % 323640 = 88741) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 323640 * t + 88741 := ⟨n / 323640, by omega⟩
  exact key _ (64728 * t + 17928) 899 (323640 * t * t + 178381 * t + 24579) 12 ((899 * t + 249) * (323640 * t + 88741)) ((323640 * t + 88741) * (5394 * t + 1494)) 72
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_323640_230581 (n : Nat) (hn : 2 ≤ n) (h : n % 323640 = 230581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 323640 * t + 230581 := ⟨n / 323640, by omega⟩
  exact key _ (64728 * t + 46296) 899 (25920 * t + 18467) 1 (72 * (323640 * t + 230581)) ((323640 * t + 230581) * (64728 * t + 46296)) (899 * t + 643)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_323640_257941 (n : Nat) (hn : 2 ≤ n) (h : n % 323640 = 257941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 323640 * t + 257941 := ⟨n / 323640, by omega⟩
  exact key _ (64728 * t + 51768) 899 (360 * t + 287) 72 (1 * (323640 * t + 257941)) ((323640 * t + 257941) * (899 * t + 719)) (64728 * t + 51768)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_324220_62661 (n : Nat) (hn : 2 ≤ n) (h : n % 324220 = 62661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 324220 * t + 62661 := ⟨n / 324220, by omega⟩
  exact key _ (64844 * t + 12644) 559 (67280 * t + 13003) 1 (116 * (324220 * t + 62661)) ((324220 * t + 62661) * (64844 * t + 12644)) (559 * t + 109)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_324220_258701 (n : Nat) (hn : 2 ≤ n) (h : n % 324220 = 258701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 324220 * t + 258701 := ⟨n / 324220, by omega⟩
  exact key _ (64844 * t + 51852) 559 (580 * t + 463) (1 * (324220 * t + 258701)) 116 (64844 * t + 51852) ((324220 * t + 258701) * (559 * t + 447))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_326155_307341 (n : Nat) (hn : 2 ≤ n) (h : n % 326155 = 307341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 326155 * t + 307341 := ⟨n / 326155, by omega⟩
  exact keyI _ (1130829 * t + 1065598) 65231 (1 * t + 1) 1 1130829 (by omega) (by omega) (by omega)

theorem mod_326895_319981 (n : Nat) (hn : 2 ≤ n) (h : n % 326895 = 319981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 326895 * t + 319981 := ⟨n / 326895, by omega⟩
  exact key _ (65379 * t + 64418) 2109 (1 * t + 1) 31 (2109 * t + 2078) ((326895 * t + 319981) * (2109 * t + 2078)) (31 * (326895 * t + 319981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_327590_168641 (n : Nat) (hn : 2 ≤ n) (h : n % 327590 = 168641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 327590 * t + 168641 := ⟨n / 327590, by omega⟩
  exact keyI _ (169 * t + 87) 82 (1 * t + 1) 799 169 (by omega) (by omega) (by omega)

theorem mod_327590_327421 (n : Nat) (hn : 2 ≤ n) (h : n % 327590 = 327421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 327590 * t + 327421 := ⟨n / 327590, by omega⟩
  exact keyI _ (158949 * t + 158867) 82 (1 * t + 1) 799 158949 (by omega) (by omega) (by omega)

theorem mod_331485_324031 (n : Nat) (hn : 2 ≤ n) (h : n % 331485 = 324031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 331485 * t + 324031 := ⟨n / 331485, by omega⟩
  exact key _ (66297 * t + 65208) 2009 (1 * t + 1) 33 (2009 * t + 1976) ((331485 * t + 324031) * (2009 * t + 1976)) (33 * (331485 * t + 324031))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_332519_71707 (n : Nat) (hn : 2 ≤ n) (h : n % 332519 = 71707) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 332519 * t + 71707 := ⟨n / 332519, by omega⟩
  exact keyII _ (51 * t + 11) 652 51 2 (1 * t + 13) (by omega) (by omega) (by omega)

theorem mod_332519_202113 (n : Nat) (hn : 2 ≤ n) (h : n % 332519 = 202113) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 332519 * t + 202113 := ⟨n / 332519, by omega⟩
  exact keyII _ (51 * t + 31) 326 51 4 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_332519_280499 (n : Nat) (hn : 2 ≤ n) (h : n % 332519 = 280499) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 332519 * t + 280499 := ⟨n / 332519, by omega⟩
  exact keyII _ (326 * t + 275) 51 326 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_332519_306509 (n : Nat) (hn : 2 ≤ n) (h : n % 332519 = 306509) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 332519 * t + 306509 := ⟨n / 332519, by omega⟩
  exact keyII _ (652 * t + 601) 51 652 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_333465_331411 (n : Nat) (hn : 2 ≤ n) (h : n % 333465 = 331411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 333465 * t + 331411 := ⟨n / 333465, by omega⟩
  exact key _ (66693 * t + 66693) 2054 (1) 33 2021 ((333465 * t + 331411) * (2021 * t + 2021)) ((333465 * t + 331411) * (33 * t + 33))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_334180_256761 (n : Nat) (hn : 2 ≤ n) (h : n % 334180 = 256761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 334180 * t + 256761 := ⟨n / 334180, by omega⟩
  exact key _ (66836 * t + 51460) 539 (1 * t + 1) 124 (539 * t + 415) ((334180 * t + 256761) * (539 * t + 415)) (124 * (334180 * t + 256761))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_334180_331101 (n : Nat) (hn : 2 ≤ n) (h : n % 334180 = 331101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 334180 * t + 331101 := ⟨n / 334180, by omega⟩
  exact key _ (66836 * t + 66493) 1364 (1 * t + 1) 7 (1364 * t + 1357) ((334180 * t + 331101) * (9548 * t + 9499)) (49 * (334180 * t + 331101))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_336490_328441 (n : Nat) (hn : 2 ≤ n) (h : n % 336490 = 328441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 336490 * t + 328441 := ⟨n / 336490, by omega⟩
  exact keyI _ (3219 * t + 3142) 77 (1 * t + 1) 874 3219 (by omega) (by omega) (by omega)

theorem mod_336490_333271 (n : Nat) (hn : 2 ≤ n) (h : n % 336490 = 333271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 336490 * t + 333271 := ⟨n / 336490, by omega⟩
  exact keyI _ (8049 * t + 7972) 77 (1 * t + 1) 874 8049 (by omega) (by omega) (by omega)

theorem mod_341325_144856 (n : Nat) (hn : 2 ≤ n) (h : n % 341325 = 144856) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 341325 * t + 144856 := ⟨n / 341325, by omega⟩
  exact key _ (68265 * t + 29045) 369 (341325 * t * t + 290081 * t + 61633) 185 ((369 * t + 157) * (341325 * t + 144856)) ((341325 * t + 144856) * (369 * t + 157)) 185
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_341325_161506 (n : Nat) (hn : 2 ≤ n) (h : n % 341325 = 161506) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 341325 * t + 161506 := ⟨n / 341325, by omega⟩
  exact key _ (68265 * t + 32375) 369 (341325 * t * t + 323381 * t + 76595) 5 ((369 * t + 175) * (341325 * t + 161506)) ((341325 * t + 161506) * (13653 * t + 6475)) 185
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_341325_336331 (n : Nat) (hn : 2 ≤ n) (h : n % 341325 = 336331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 341325 * t + 336331 := ⟨n / 341325, by omega⟩
  exact key _ (68265 * t + 67340) 369 (1 * t + 1) 5 (369 * t + 364) ((341325 * t + 336331) * (13653 * t + 13468)) (185 * (341325 * t + 336331))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_343170_145981 (n : Nat) (hn : 2 ≤ n) (h : n % 343170 = 145981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 343170 * t + 145981 := ⟨n / 343170, by omega⟩
  exact keyI _ 31 2214 5 (449 * t + 191) 449 (by omega) (by omega) (by omega)

theorem mod_343170_342721 (n : Nat) (hn : 2 ≤ n) (h : n % 343170 = 342721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 343170 * t + 342721 := ⟨n / 343170, by omega⟩
  exact key _ (68634 * t + 68634) 449 (5) 31 2214 ((343170 * t + 342721) * (2214 * t + 2214)) ((343170 * t + 342721) * (31 * t + 31))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_344100_79381 (n : Nat) (hn : 2 ≤ n) (h : n % 344100 = 79381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 344100 * t + 79381 := ⟨n / 344100, by omega⟩
  exact key _ (68820 * t + 15965) 444 (3875 * t + 894) 31 (5 * (344100 * t + 79381)) ((344100 * t + 79381) * (2220 * t + 515)) (13764 * t + 3193)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_344100_125881 (n : Nat) (hn : 2 ≤ n) (h : n % 344100 = 125881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 344100 * t + 125881 := ⟨n / 344100, by omega⟩
  exact key _ (68820 * t + 25265) 444 (24025 * t + 8789) 5 (31 * (344100 * t + 125881)) ((344100 * t + 125881) * (13764 * t + 5053)) (2220 * t + 815)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_344100_218881 (n : Nat) (hn : 2 ≤ n) (h : n % 344100 = 218881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 344100 * t + 218881 := ⟨n / 344100, by omega⟩
  exact key _ (68820 * t + 43865) 444 (344100 * t * t + 438206 * t + 139512) 5 ((444 * t + 283) * (344100 * t + 218881)) ((344100 * t + 218881) * (13764 * t + 8773)) 155
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_344100_339781 (n : Nat) (hn : 2 ≤ n) (h : n % 344100 = 339781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 344100 * t + 339781 := ⟨n / 344100, by omega⟩
  exact key _ (68820 * t + 68045) 444 (1 * t + 1) 5 (444 * t + 439) ((344100 * t + 339781) * (13764 * t + 13609)) (155 * (344100 * t + 339781))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_345015_79561 (n : Nat) (hn : 2 ≤ n) (h : n % 345015 = 79561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 345015 * t + 79561 := ⟨n / 345015, by omega⟩
  exact keyI _ (2294 * t + 529) 4059 (1 * t + 2) 17 2294 (by omega) (by omega) (by omega)

theorem mod_345015_342721 (n : Nat) (hn : 2 ≤ n) (h : n % 345015 = 342721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 345015 * t + 342721 := ⟨n / 345015, by omega⟩
  exact keyI _ (610469 * t + 606410) 4059 (1 * t + 1) 17 610469 (by omega) (by omega) (by omega)

theorem mod_350610_297961 (n : Nat) (hn : 2 ≤ n) (h : n % 350610 = 297961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 350610 * t + 297961 := ⟨n / 350610, by omega⟩
  exact key _ (70122 * t + 60671) 5394 (350610 * t * t + 601316 * t + 257802) 1 ((5394 * t + 4667) * (350610 * t + 297961)) ((350610 * t + 297961) * (70122 * t + 60671)) 13
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_353430_139231 (n : Nat) (hn : 2 ≤ n) (h : n % 353430 = 139231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 353430 * t + 139231 := ⟨n / 353430, by omega⟩
  exact key _ (70686 * t + 27965) 594 (353430 * t * t + 279056 * t + 55083) 17 ((594 * t + 235) * (353430 * t + 139231)) ((353430 * t + 139231) * (4158 * t + 1645)) 119
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_354090_262381 (n : Nat) (hn : 2 ≤ n) (h : n % 354090 = 262381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 354090 * t + 262381 := ⟨n / 354090, by omega⟩
  exact keyI _ 66 1073 1 (1139 * t + 844) 1139 (by omega) (by omega) (by omega)

theorem mod_355320_51661 (n : Nat) (hn : 2 ≤ n) (h : n % 355320 = 51661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 355320 * t + 51661 := ⟨n / 355320, by omega⟩
  exact keyI _ (13859 * t + 2015) 11844 (1 * t + 1) 6 13859 (by omega) (by omega) (by omega)

theorem mod_355320_341461 (n : Nat) (hn : 2 ≤ n) (h : n % 355320 = 341461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 355320 * t + 341461 := ⟨n / 355320, by omega⟩
  exact keyI _ (303659 * t + 291815) 11844 (1 * t + 1) 6 303659 (by omega) (by omega) (by omega)

theorem mod_363055_344541 (n : Nat) (hn : 2 ≤ n) (h : n % 363055 = 344541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 363055 * t + 344541 := ⟨n / 363055, by omega⟩
  exact keyI _ (804 * t + 763) 41 (1 * t + 1) 1771 804 (by omega) (by omega) (by omega)

theorem mod_363055_362251 (n : Nat) (hn : 2 ≤ n) (h : n % 363055 = 362251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 363055 * t + 362251 := ⟨n / 363055, by omega⟩
  exact keyI _ (18514 * t + 18473) 41 (1 * t + 1) 1771 18514 (by omega) (by omega) (by omega)

theorem mod_365190_334531 (n : Nat) (hn : 2 ≤ n) (h : n % 365190 = 334531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 365190 * t + 334531 := ⟨n / 365190, by omega⟩
  exact keyI _ (3359 * t + 3077) 282 (1 * t + 1) 259 3359 (by omega) (by omega) (by omega)

theorem mod_365190_361831 (n : Nat) (hn : 2 ≤ n) (h : n % 365190 = 361831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 365190 * t + 361831 := ⟨n / 365190, by omega⟩
  exact keyI _ (30659 * t + 30377) 282 (1 * t + 1) 259 30659 (by omega) (by omega) (by omega)

theorem mod_365930_303581 (n : Nat) (hn : 2 ≤ n) (h : n % 365930 = 303581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 365930 * t + 303581 := ⟨n / 365930, by omega⟩
  exact keyI _ (11609 * t + 9631) 1978 (1 * t + 1) 37 11609 (by omega) (by omega) (by omega)

theorem mod_365930_354321 (n : Nat) (hn : 2 ≤ n) (h : n % 365930 = 354321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 365930 * t + 354321 := ⟨n / 365930, by omega⟩
  exact keyI _ (62349 * t + 60371) 1978 (1 * t + 1) 37 62349 (by omega) (by omega) (by omega)

theorem mod_366130_94631 (n : Nat) (hn : 2 ≤ n) (h : n % 366130 = 94631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 366130 * t + 94631 := ⟨n / 366130, by omega⟩
  exact key _ (73226 * t + 19082) 779 (366130 * t * t + 190041 * t + 24660) 47 ((779 * t + 203) * (366130 * t + 94631)) ((366130 * t + 94631) * (1558 * t + 406)) 94
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_366130_358141 (n : Nat) (hn : 2 ≤ n) (h : n % 366130 = 358141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 366130 * t + 358141 := ⟨n / 366130, by omega⟩
  exact keyI _ (1879 * t + 1838) 41 (1 * t + 1) 1786 1879 (by omega) (by omega) (by omega)

theorem mod_366130_364251 (n : Nat) (hn : 2 ≤ n) (h : n % 366130 = 364251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 366130 * t + 364251 := ⟨n / 366130, by omega⟩
  exact keyI _ (7989 * t + 7948) 41 (1 * t + 1) 1786 7989 (by omega) (by omega) (by omega)

theorem mod_366130_364411 (n : Nat) (hn : 2 ≤ n) (h : n % 366130 = 364411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 366130 * t + 364411 := ⟨n / 366130, by omega⟩
  exact key _ (73226 * t + 73038) 779 (1 * t + 1) 2 (779 * t + 777) ((366130 * t + 364411) * (36613 * t + 36519)) (94 * (366130 * t + 364411))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_368590_342901 (n : Nat) (hn : 2 ≤ n) (h : n % 368590 = 342901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 368590 * t + 342901 := ⟨n / 368590, by omega⟩
  exact keyI _ (12899 * t + 12000) 899 (1 * t + 1) 82 12899 (by omega) (by omega) (by omega)

theorem mod_368590_366781 (n : Nat) (hn : 2 ≤ n) (h : n % 368590 = 366781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 368590 * t + 366781 := ⟨n / 368590, by omega⟩
  exact key _ (73718 * t + 73594) 1189 (1 * t + 1) 2 (1189 * t + 1187) ((368590 * t + 366781) * (36859 * t + 36797)) (62 * (368590 * t + 366781))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_370370_125581 (n : Nat) (hn : 2 ≤ n) (h : n % 370370 = 125581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 370370 * t + 125581 := ⟨n / 370370, by omega⟩
  exact key _ (74074 * t + 25168) 259 (370370 * t * t + 251421 * t + 42669) 143 ((259 * t + 88) * (370370 * t + 125581)) ((370370 * t + 125581) * (518 * t + 176)) 286
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_370370_155611 (n : Nat) (hn : 2 ≤ n) (h : n % 370370 = 155611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 370370 * t + 155611 := ⟨n / 370370, by omega⟩
  exact key _ (74074 * t + 31174) 259 (408980 * t + 171833) 1 (286 * (370370 * t + 155611)) ((370370 * t + 155611) * (74074 * t + 31174)) (259 * t + 109)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_370370_295751 (n : Nat) (hn : 2 ≤ n) (h : n % 370370 = 295751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 370370 * t + 295751 := ⟨n / 370370, by omega⟩
  exact key _ (74074 * t + 59202) 259 (1430 * t + 1143) 286 (1 * (370370 * t + 295751)) ((370370 * t + 295751) * (259 * t + 207)) (74074 * t + 59202)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_371735_228866 (n : Nat) (hn : 2 ≤ n) (h : n % 371735 = 228866) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 371735 * t + 228866 := ⟨n / 371735, by omega⟩
  exact key _ (74347 * t + 45885) 559 (12635 * t + 7779) 7 (19 * (371735 * t + 228866)) ((371735 * t + 228866) * (10621 * t + 6555)) (3913 * t + 2415)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_375060_141541 (n : Nat) (hn : 2 ≤ n) (h : n % 375060 = 141541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 375060 * t + 141541 := ⟨n / 375060, by omega⟩
  exact key _ (75012 * t + 28388) 399 (176720 * t + 66691) 1 (188 * (375060 * t + 141541)) ((375060 * t + 141541) * (75012 * t + 28388)) (399 * t + 151)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_375060_299461 (n : Nat) (hn : 2 ≤ n) (h : n % 375060 = 299461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 375060 * t + 299461 := ⟨n / 375060, by omega⟩
  exact key _ (75012 * t + 59972) 399 (940 * t + 751) (1 * (375060 * t + 299461)) 188 (75012 * t + 59972) ((375060 * t + 299461) * (399 * t + 319))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_382580_107161 (n : Nat) (hn : 2 ≤ n) (h : n % 382580 = 107161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 382580 * t + 107161 := ⟨n / 382580, by omega⟩
  exact key _ (76516 * t + 21780) 1739 (382580 * t * t + 216061 * t + 30503) 22 ((1739 * t + 495) * (382580 * t + 107161)) ((382580 * t + 107161) * (3478 * t + 990)) 44
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_382580_376001 (n : Nat) (hn : 2 ≤ n) (h : n % 382580 = 376001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 382580 * t + 376001 := ⟨n / 382580, by omega⟩
  exact key _ (76516 * t + 75548) 1739 (1 * t + 1) 22 (1739 * t + 1717) ((382580 * t + 376001) * (3478 * t + 3434)) (44 * (382580 * t + 376001))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_385710_329941 (n : Nat) (hn : 2 ≤ n) (h : n % 385710 = 329941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 385710 * t + 329941 := ⟨n / 385710, by omega⟩
  exact key _ (77142 * t + 66048) 299 (1 * t + 1) 43 (299 * t + 256) ((385710 * t + 329941) * (1794 * t + 1536)) (258 * (385710 * t + 329941))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_386835_220831 (n : Nat) (hn : 2 ≤ n) (h : n % 386835 = 220831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 386835 * t + 220831 := ⟨n / 386835, by omega⟩
  exact keyI _ (254 * t + 145) 1887 (1 * t + 8) 41 254 (by omega) (by omega) (by omega)

theorem mod_386835_386581 (n : Nat) (hn : 2 ≤ n) (h : n % 386835 = 386581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 386835 * t + 386581 := ⟨n / 386835, by omega⟩
  exact keyI _ (2873849 * t + 2871962) 1887 (1 * t + 1) 41 2873849 (by omega) (by omega) (by omega)

theorem mod_392370_355981 (n : Nat) (hn : 2 ≤ n) (h : n % 392370 = 355981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 392370 * t + 355981 := ⟨n / 392370, by omega⟩
  exact keyI _ (10319 * t + 9362) 957 (1 * t + 1) 82 10319 (by omega) (by omega) (by omega)

theorem mod_392370_382051 (n : Nat) (hn : 2 ≤ n) (h : n % 392370 = 382051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 392370 * t + 382051 := ⟨n / 392370, by omega⟩
  exact keyI _ (36389 * t + 35432) 957 (1 * t + 1) 82 36389 (by omega) (by omega) (by omega)

theorem mod_392805_63946 (n : Nat) (hn : 2 ≤ n) (h : n % 392805 = 63946) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 392805 * t + 63946 := ⟨n / 392805, by omega⟩
  exact key _ (78561 * t + 14535) 8729 (392805 * t * t + 136621 * t + 11831) 9 ((8729 * t + 1615) * (392805 * t + 63946)) ((392805 * t + 63946) * (8729 * t + 1615)) 9
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_393390_134821 (n : Nat) (hn : 2 ≤ n) (h : n % 393390 = 134821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 393390 * t + 134821 := ⟨n / 393390, by omega⟩
  exact key _ (78678 * t + 27218) 1269 (19220 * t + 6587) 1 (62 * (393390 * t + 134821)) ((393390 * t + 134821) * (78678 * t + 27218)) (1269 * t + 439)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_393390_313381 (n : Nat) (hn : 2 ≤ n) (h : n % 393390 = 313381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 393390 * t + 313381 := ⟨n / 393390, by omega⟩
  exact key _ (78678 * t + 62930) 1269 (310 * t + 247) 62 (1 * (393390 * t + 313381)) ((393390 * t + 313381) * (1269 * t + 1015)) (78678 * t + 62930)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_395010_47881 (n : Nat) (hn : 2 ≤ n) (h : n % 395010 = 47881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 395010 * t + 47881 := ⟨n / 395010, by omega⟩
  exact key _ (79002 * t + 9614) 189 (395010 * t * t + 95951 * t + 5829) 418 ((189 * t + 23) * (395010 * t + 47881)) ((395010 * t + 47881) * (189 * t + 23)) 418
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_404550_291601 (n : Nat) (hn : 2 ≤ n) (h : n % 404550 = 291601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 404550 * t + 291601 := ⟨n / 404550, by omega⟩
  exact key _ (80910 * t + 58500) 899 (404550 * t * t + 584101 * t + 210835) 15 ((899 * t + 650) * (404550 * t + 291601)) ((404550 * t + 291601) * (5394 * t + 3900)) 90
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_405449_143097 (n : Nat) (hn : 2 ≤ n) (h : n % 405449 = 143097) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 405449 * t + 143097 := ⟨n / 405449, by omega⟩
  exact keyII _ (17 * t + 6) 45 17 106 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_415245_413431 (n : Nat) (hn : 2 ≤ n) (h : n % 415245 = 413431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 415245 * t + 413431 := ⟨n / 415245, by omega⟩
  exact key _ (83049 * t + 83049) 1814 (1) 47 1767 ((415245 * t + 413431) * (1767 * t + 1767)) ((415245 * t + 413431) * (47 * t + 47))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_416150_310451 (n : Nat) (hn : 2 ≤ n) (h : n % 416150 = 310451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 416150 * t + 310451 := ⟨n / 416150, by omega⟩
  exact key _ (83230 * t + 62205) 574 (1 * t + 1) 145 (574 * t + 429) ((416150 * t + 310451) * (574 * t + 429)) (145 * (416150 * t + 310451))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_417725_377651 (n : Nat) (hn : 2 ≤ n) (h : n % 417725 = 377651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 417725 * t + 377651 := ⟨n / 417725, by omega⟩
  exact keyI _ 55 1519 1 (1574 * t + 1423) 1574 (by omega) (by omega) (by omega)

theorem mod_419895_386506 (n : Nat) (hn : 2 ≤ n) (h : n % 419895 = 386506) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 419895 * t + 386506 := ⟨n / 419895, by omega⟩
  exact key _ (83979 * t + 77357) 279 (1 * t + 2) 301 (279 * t + 257) ((419895 * t + 386506) * (279 * t + 257)) (301 * (419895 * t + 386506))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_420210_164431 (n : Nat) (hn : 2 ≤ n) (h : n % 420210 = 164431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 420210 * t + 164431 := ⟨n / 420210, by omega⟩
  exact key _ (84042 * t + 33176) 1449 (420210 * t * t + 330311 * t + 64910) 58 ((1449 * t + 572) * (420210 * t + 164431)) ((420210 * t + 164431) * (1449 * t + 572)) 58
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_422530_387441 (n : Nat) (hn : 2 ≤ n) (h : n % 422530 = 387441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 422530 * t + 387441 := ⟨n / 422530, by omega⟩
  exact keyI _ (289 * t + 265) 2914 (1 * t + 11) 29 289 (by omega) (by omega) (by omega)

theorem mod_422530_422241 (n : Nat) (hn : 2 ≤ n) (h : n % 422530 = 422241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 422530 * t + 422241 := ⟨n / 422530, by omega⟩
  exact keyI _ (4260389 * t + 4257475) 2914 (1 * t + 1) 29 4260389 (by omega) (by omega) (by omega)

theorem mod_426055_158551 (n : Nat) (hn : 2 ≤ n) (h : n % 426055 = 158551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 426055 * t + 158551 := ⟨n / 426055, by omega⟩
  exact keyI _ (524 * t + 195) 329 (1 * t + 1) 259 524 (by omega) (by omega) (by omega)

theorem mod_427350_424621 (n : Nat) (hn : 2 ≤ n) (h : n % 427350 = 424621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 427350 * t + 424621 := ⟨n / 427350, by omega⟩
  exact keyI _ (127469 * t + 126655) 814 (1 * t + 1) 105 127469 (by omega) (by omega) (by omega)

theorem mod_431319_73627 (n : Nat) (hn : 2 ≤ n) (h : n % 431319 = 73627) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 431319 * t + 73627 := ⟨n / 431319, by omega⟩
  exact keyII _ (41 * t + 7) 526 41 4 (1 * t + 13) (by omega) (by omega) (by omega)

theorem mod_439450_343231 (n : Nat) (hn : 2 ≤ n) (h : n % 439450 = 343231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 439450 * t + 343231 := ⟨n / 439450, by omega⟩
  exact keyI _ (3229 * t + 2522) 87890 (1 * t + 28) 1 3229 (by omega) (by omega) (by omega)

theorem mod_439450_436221 (n : Nat) (hn : 2 ≤ n) (h : n % 439450 = 436221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 439450 * t + 436221 := ⟨n / 439450, by omega⟩
  exact keyI _ (11961369 * t + 11873479) 87890 (1 * t + 1) 1 11961369 (by omega) (by omega) (by omega)

theorem mod_442035_326611 (n : Nat) (hn : 2 ≤ n) (h : n % 442035 = 326611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 442035 * t + 326611 := ⟨n / 442035, by omega⟩
  exact keyI _ (30779 * t + 22742) 8037 (1 * t + 1) 11 30779 (by omega) (by omega) (by omega)

theorem mod_442035_411256 (n : Nat) (hn : 2 ≤ n) (h : n % 442035 = 411256) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 442035 * t + 411256 := ⟨n / 442035, by omega⟩
  exact keyI _ (115424 * t + 107387) 8037 (1 * t + 1) 11 115424 (by omega) (by omega) (by omega)

theorem mod_445005_344116 (n : Nat) (hn : 2 ≤ n) (h : n % 445005 = 344116) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 445005 * t + 344116 := ⟨n / 445005, by omega⟩
  exact key _ (89001 * t + 69003) 899 (4455 * t + 3445) 11 (9 * (445005 * t + 344116)) ((445005 * t + 344116) * (8091 * t + 6273)) (9889 * t + 7667)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_447720_365821 (n : Nat) (hn : 2 ≤ n) (h : n % 447720 = 365821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 447720 * t + 365821 := ⟨n / 447720, by omega⟩
  exact key _ (89544 * t + 73185) 104 (1 * t + 2) 123 (104 * t + 85) ((447720 * t + 365821) * (728 * t + 595)) (861 * (447720 * t + 365821))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_457560_131221 (n : Nat) (hn : 2 ≤ n) (h : n % 457560 = 131221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 457560 * t + 131221 := ⟨n / 457560, by omega⟩
  exact keyI _ (4139 * t + 1187) 2952 (1 * t + 1) 31 4139 (by omega) (by omega) (by omega)

theorem mod_461390_175161 (n : Nat) (hn : 2 ≤ n) (h : n % 461390 = 175161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 461390 * t + 175161 := ⟨n / 461390, by omega⟩
  exact keyI _ 86 1073 1 (1159 * t + 440) 1159 (by omega) (by omega) (by omega)

theorem mod_467400_345421 (n : Nat) (hn : 2 ≤ n) (h : n % 467400 = 345421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 467400 * t + 345421 := ⟨n / 467400, by omega⟩
  exact key _ (93480 * t + 69240) 779 (467400 * t * t + 691621 * t + 255851) 12 ((779 * t + 577) * (467400 * t + 345421)) ((467400 * t + 345421) * (7790 * t + 5770)) 120
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_467400_391021 (n : Nat) (hn : 2 ≤ n) (h : n % 467400 = 391021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 467400 * t + 391021 := ⟨n / 467400, by omega⟩
  exact key _ (93480 * t + 78360) 779 (467400 * t * t + 782821 * t + 327775) 12 ((779 * t + 653) * (467400 * t + 391021)) ((467400 * t + 391021) * (7790 * t + 6530)) 120
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_470270_280641 (n : Nat) (hn : 2 ≤ n) (h : n % 470270 = 280641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 470270 * t + 280641 := ⟨n / 470270, by omega⟩
  exact keyI _ (5689 * t + 3395) 2294 (1 * t + 1) 41 5689 (by omega) (by omega) (by omega)

theorem mod_470270_467691 (n : Nat) (hn : 2 ≤ n) (h : n % 470270 = 467691) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 470270 * t + 467691 := ⟨n / 470270, by omega⟩
  exact key _ (94054 * t + 94054) 2579 (1) 37 2542 ((470270 * t + 467691) * (2542 * t + 2542)) ((470270 * t + 467691) * (37 * t + 37))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_473860_464921 (n : Nat) (hn : 2 ≤ n) (h : n % 473860 = 464921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 473860 * t + 464921 := ⟨n / 473860, by omega⟩
  exact keyI _ (86619 * t + 84985) 1634 (1 * t + 1) 58 86619 (by omega) (by omega) (by omega)

theorem mod_476010_252991 (n : Nat) (hn : 2 ≤ n) (h : n % 476010 = 252991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 476010 * t + 252991 := ⟨n / 476010, by omega⟩
  exact key _ (95202 * t + 51041) 2214 (476010 * t * t + 508196 * t + 135637) 1 ((2214 * t + 1187) * (476010 * t + 252991)) ((476010 * t + 252991) * (95202 * t + 51041)) 43
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_476010_473581 (n : Nat) (hn : 2 ≤ n) (h : n % 476010 = 473581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 476010 * t + 473581 := ⟨n / 476010, by omega⟩
  exact key _ (95202 * t + 95159) 2214 (1 * t + 1) 1 (2214 * t + 2213) ((476010 * t + 473581) * (95202 * t + 95159)) (43 * (476010 * t + 473581))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_477855_117181 (n : Nat) (hn : 2 ≤ n) (h : n % 477855 = 117181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 477855 * t + 117181 := ⟨n / 477855, by omega⟩
  exact keyI _ 259 369 2 (314 * t + 77) 314 (by omega) (by omega) (by omega)

theorem mod_477855_477541 (n : Nat) (hn : 2 ≤ n) (h : n % 477855 = 477541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 477855 * t + 477541 := ⟨n / 477855, by omega⟩
  exact key _ (95571 * t + 95571) 314 (2) 259 369 ((477855 * t + 477541) * (369 * t + 369)) ((477855 * t + 477541) * (259 * t + 259))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_482220_220141 (n : Nat) (hn : 2 ≤ n) (h : n % 482220 = 220141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 482220 * t + 220141 := ⟨n / 482220, by omega⟩
  exact keyI _ 27 3572 1 (3599 * t + 1643) 3599 (by omega) (by omega) (by omega)

theorem mod_482220_478621 (n : Nat) (hn : 2 ≤ n) (h : n % 482220 = 478621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 482220 * t + 478621 := ⟨n / 482220, by omega⟩
  exact key _ (96444 * t + 96444) 3599 (1) 27 3572 ((482220 * t + 478621) * (3572 * t + 3572)) ((482220 * t + 478621) * (27 * t + 27))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_485460_256681 (n : Nat) (hn : 2 ≤ n) (h : n % 485460 = 256681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 485460 * t + 256681 := ⟨n / 485460, by omega⟩
  exact key _ (97092 * t + 51516) 899 (14580 * t + 7709) 4 (27 * (485460 * t + 256681)) ((485460 * t + 256681) * (24273 * t + 12879)) (3596 * t + 1908)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_485460_357121 (n : Nat) (hn : 2 ≤ n) (h : n % 485460 = 357121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 485460 * t + 357121 := ⟨n / 485460, by omega⟩
  exact key _ (97092 * t + 71604) 899 (2160 * t + 1589) 27 (4 * (485460 * t + 357121)) ((485460 * t + 357121) * (3596 * t + 2652)) (24273 * t + 17901)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_485460_387361 (n : Nat) (hn : 2 ≤ n) (h : n % 485460 = 387361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 485460 * t + 387361 := ⟨n / 485460, by omega⟩
  exact key _ (97092 * t + 77652) 899 (540 * t + 431) 108 (1 * (485460 * t + 387361)) ((485460 * t + 387361) * (899 * t + 719)) (97092 * t + 77652)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_491150_15581 (n : Nat) (hn : 2 ≤ n) (h : n % 491150 = 15581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 491150 * t + 15581 := ⟨n / 491150, by omega⟩
  exact key _ (98230 * t + 3135) 94 (26125 * t + 831) (5 * (491150 * t + 15581)) 209 (19646 * t + 627) ((491150 * t + 15581) * (470 * t + 15))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_491150_308181 (n : Nat) (hn : 2 ≤ n) (h : n % 491150 = 308181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 491150 * t + 308181 := ⟨n / 491150, by omega⟩
  exact key _ (98230 * t + 61655) 94 (1092025 * t + 685211) 5 (209 * (491150 * t + 308181)) ((491150 * t + 308181) * (19646 * t + 12331)) (470 * t + 295)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_491150_383051 (n : Nat) (hn : 2 ≤ n) (h : n % 491150 = 383051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 491150 * t + 383051 := ⟨n / 491150, by omega⟩
  exact keyI _ (2349 * t + 1832) 517 (1 * t + 1) 190 2349 (by omega) (by omega) (by omega)

theorem mod_491150_488801 (n : Nat) (hn : 2 ≤ n) (h : n % 491150 = 488801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 491150 * t + 488801 := ⟨n / 491150, by omega⟩
  exact keyI _ (108099 * t + 107582) 517 (1 * t + 1) 190 108099 (by omega) (by omega) (by omega)

theorem mod_493210_493021 (n : Nat) (hn : 2 ≤ n) (h : n % 493210 = 493021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 493210 * t + 493021 := ⟨n / 493210, by omega⟩
  exact key _ (98642 * t + 98642) 189 (17) 31 3182 ((493210 * t + 493021) * (3182 * t + 3182)) ((493210 * t + 493021) * (31 * t + 31))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_494450_253751 (n : Nat) (hn : 2 ≤ n) (h : n % 494450 = 253751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 494450 * t + 253751 := ⟨n / 494450, by omega⟩
  exact key _ (98890 * t + 50930) 899 (494450 * t * t + 508401 * t + 130686) 1 ((899 * t + 463) * (494450 * t + 253751)) ((494450 * t + 253751) * (98890 * t + 50930)) 110
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_494450_332751 (n : Nat) (hn : 2 ≤ n) (h : n % 494450 = 332751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 494450 * t + 332751 := ⟨n / 494450, by omega⟩
  exact keyI _ (2749 * t + 1850) 899 (1 * t + 1) 110 2749 (by omega) (by omega) (by omega)

theorem mod_494450_491701 (n : Nat) (hn : 2 ≤ n) (h : n % 494450 = 491701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 494450 * t + 491701 := ⟨n / 494450, by omega⟩
  exact keyI _ (161699 * t + 160800) 899 (1 * t + 1) 110 161699 (by omega) (by omega) (by omega)

end FiveOverN
