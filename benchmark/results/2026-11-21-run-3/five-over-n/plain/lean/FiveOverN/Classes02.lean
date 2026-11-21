import FiveOverN.Key

namespace FiveOverN

theorem mod_215_206 (n : Nat) (hn : 2 ≤ n) (h : n % 215 = 206) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 215 * t + 206 := ⟨n / 215, by omega⟩
  exact keyI _ (24 * t + 23) 1 (1 * t + 1) 43 24 (by omega) (by omega) (by omega)

theorem mod_215_211 (n : Nat) (hn : 2 ≤ n) (h : n % 215 = 211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 215 * t + 211 := ⟨n / 215, by omega⟩
  exact keyI _ (54 * t + 53) 1 (1 * t + 1) 43 54 (by omega) (by omega) (by omega)

theorem mod_235_151 (n : Nat) (hn : 2 ≤ n) (h : n % 235 = 151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 235 * t + 151 := ⟨n / 235, by omega⟩
  exact keyI _ (14 * t + 9) 47 (1 * t + 4) 1 14 (by omega) (by omega) (by omega)

theorem mod_235_176 (n : Nat) (hn : 2 ≤ n) (h : n % 235 = 176) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 235 * t + 176 := ⟨n / 235, by omega⟩
  exact keyI _ 1 47 12 (4 * t + 3) 4 (by omega) (by omega) (by omega)

theorem mod_235_186 (n : Nat) (hn : 2 ≤ n) (h : n % 235 = 186) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 235 * t + 186 := ⟨n / 235, by omega⟩
  exact keyI _ 1 47 2 (24 * t + 19) 24 (by omega) (by omega) (by omega)

theorem mod_235_221 (n : Nat) (hn : 2 ≤ n) (h : n % 235 = 221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 235 * t + 221 := ⟨n / 235, by omega⟩
  exact keyI _ (789 * t + 742) 47 (1 * t + 1) 1 789 (by omega) (by omega) (by omega)

theorem mod_235_231 (n : Nat) (hn : 2 ≤ n) (h : n % 235 = 231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 235 * t + 231 := ⟨n / 235, by omega⟩
  exact keyI _ (59 * t + 58) 1 (1 * t + 1) 47 59 (by omega) (by omega) (by omega)

theorem mod_255_91 (n : Nat) (hn : 2 ≤ n) (h : n % 255 = 91) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 255 * t + 91 := ⟨n / 255, by omega⟩
  exact keyI _ (14 * t + 5) 51 (1 * t + 4) 1 14 (by omega) (by omega) (by omega)

theorem mod_255_241 (n : Nat) (hn : 2 ≤ n) (h : n % 255 = 241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 255 * t + 241 := ⟨n / 255, by omega⟩
  exact keyI _ (929 * t + 878) 51 (1 * t + 1) 1 929 (by omega) (by omega) (by omega)

theorem mod_259_239 (n : Nat) (hn : 2 ≤ n) (h : n % 259 = 239) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 259 * t + 239 := ⟨n / 259, by omega⟩
  exact keyII _ (13 * t + 12) 1 13 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_259_246 (n : Nat) (hn : 2 ≤ n) (h : n % 259 = 246) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 259 * t + 246 := ⟨n / 259, by omega⟩
  exact keyII _ (1 * t + 1) 13 1 4 (1 * t + 14) (by omega) (by omega) (by omega)

theorem mod_279_136 (n : Nat) (hn : 2 ≤ n) (h : n % 279 = 136) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 279 * t + 136 := ⟨n / 279, by omega⟩
  exact keyII _ (2 * t + 1) 7 2 4 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_279_199 (n : Nat) (hn : 2 ≤ n) (h : n % 279 = 199) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 279 * t + 199 := ⟨n / 279, by omega⟩
  exact keyII _ (7 * t + 5) 2 7 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_290_61 (n : Nat) (hn : 2 ≤ n) (h : n % 290 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 290 * t + 61 := ⟨n / 290, by omega⟩
  exact key _ (58 * t + 18) 29 (290 * t * t + 151 * t + 19) 2 ((29 * t + 9) * (290 * t + 61)) ((290 * t + 61) * (29 * t + 9)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_299_196 (n : Nat) (hn : 2 ≤ n) (h : n % 299 = 196) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 299 * t + 196 := ⟨n / 299, by omega⟩
  exact keyII _ (3 * t + 2) 10 3 2 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_299_209 (n : Nat) (hn : 2 ≤ n) (h : n % 299 = 209) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 299 * t + 209 := ⟨n / 299, by omega⟩
  exact keyII _ (10 * t + 7) 3 10 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_310_161 (n : Nat) (hn : 2 ≤ n) (h : n % 310 = 161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 310 * t + 161 := ⟨n / 310, by omega⟩
  exact keyI _ (129 * t + 67) 62 (1 * t + 1) 1 129 (by omega) (by omega) (by omega)

theorem mod_310_181 (n : Nat) (hn : 2 ≤ n) (h : n % 310 = 181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 310 * t + 181 := ⟨n / 310, by omega⟩
  exact keyI _ (149 * t + 87) 62 (1 * t + 1) 1 149 (by omega) (by omega) (by omega)

theorem mod_319_279 (n : Nat) (hn : 2 ≤ n) (h : n % 319 = 279) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 319 * t + 279 := ⟨n / 319, by omega⟩
  exact keyII _ (8 * t + 7) 1 8 8 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_319_311 (n : Nat) (hn : 2 ≤ n) (h : n % 319 = 311) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 319 * t + 311 := ⟨n / 319, by omega⟩
  exact keyII _ (1 * t + 1) 8 1 8 (1 * t + 9) (by omega) (by omega) (by omega)

theorem mod_329_106 (n : Nat) (hn : 2 ≤ n) (h : n % 329 = 106) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 329 * t + 106 := ⟨n / 329, by omega⟩
  exact keyII _ (3 * t + 1) 11 3 2 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_329_148 (n : Nat) (hn : 2 ≤ n) (h : n % 329 = 148) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 329 * t + 148 := ⟨n / 329, by omega⟩
  exact keyII _ (2 * t + 1) 33 2 1 (1 * t + 17) (by omega) (by omega) (by omega)

theorem mod_329_239 (n : Nat) (hn : 2 ≤ n) (h : n % 329 = 239) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 329 * t + 239 := ⟨n / 329, by omega⟩
  exact keyII _ (11 * t + 8) 3 11 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_329_274 (n : Nat) (hn : 2 ≤ n) (h : n % 329 = 274) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 329 * t + 274 := ⟨n / 329, by omega⟩
  exact keyII _ (6 * t + 5) 1 6 11 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_329_309 (n : Nat) (hn : 2 ≤ n) (h : n % 329 = 309) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 329 * t + 309 := ⟨n / 329, by omega⟩
  exact keyII _ (33 * t + 31) 2 33 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_329_323 (n : Nat) (hn : 2 ≤ n) (h : n % 329 = 323) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 329 * t + 323 := ⟨n / 329, by omega⟩
  exact keyII _ (1 * t + 1) 6 1 11 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_344_321 (n : Nat) (hn : 2 ≤ n) (h : n % 344 = 321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 344 * t + 321 := ⟨n / 344, by omega⟩
  exact keyII _ (1 * t + 1) 23 1 3 (1 * t + 24) (by omega) (by omega) (by omega)

theorem mod_344_329 (n : Nat) (hn : 2 ≤ n) (h : n % 344 = 329) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 344 * t + 329 := ⟨n / 344, by omega⟩
  exact keyII _ (23 * t + 22) 1 23 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_380_101 (n : Nat) (hn : 2 ≤ n) (h : n % 380 = 101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 380 * t + 101 := ⟨n / 380, by omega⟩
  exact key _ (76 * t + 24) 19 (380 * t * t + 221 * t + 32) 2 ((19 * t + 6) * (380 * t + 101)) ((380 * t + 101) * (38 * t + 12)) 4
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_380_241 (n : Nat) (hn : 2 ≤ n) (h : n % 380 = 241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 380 * t + 241 := ⟨n / 380, by omega⟩
  exact key _ (76 * t + 52) 19 (380 * t * t + 501 * t + 165) 2 ((19 * t + 13) * (380 * t + 241)) ((380 * t + 241) * (38 * t + 26)) 4
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_399_274 (n : Nat) (hn : 2 ≤ n) (h : n % 399 = 274) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 399 * t + 274 := ⟨n / 399, by omega⟩
  exact keyII _ (16 * t + 11) 5 16 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_399_316 (n : Nat) (hn : 2 ≤ n) (h : n % 399 = 316) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 399 * t + 316 := ⟨n / 399, by omega⟩
  exact keyII _ (5 * t + 4) 16 5 1 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_430_341 (n : Nat) (hn : 2 ≤ n) (h : n % 430 = 341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 430 * t + 341 := ⟨n / 430, by omega⟩
  exact keyI _ 1 86 3 (29 * t + 23) 29 (by omega) (by omega) (by omega)

theorem mod_435_181 (n : Nat) (hn : 2 ≤ n) (h : n % 435 = 181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 435 * t + 181 := ⟨n / 435, by omega⟩
  exact keyI _ (149 * t + 62) 87 (1 * t + 1) 1 149 (by omega) (by omega) (by omega)

theorem mod_435_271 (n : Nat) (hn : 2 ≤ n) (h : n % 435 = 271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 435 * t + 271 := ⟨n / 435, by omega⟩
  exact key _ (87 * t + 60) 29 (435 * t * t + 571 * t + 187) 3 ((29 * t + 20) * (435 * t + 271)) ((435 * t + 271) * (29 * t + 20)) 3
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_435_286 (n : Nat) (hn : 2 ≤ n) (h : n % 435 = 286) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 435 * t + 286 := ⟨n / 435, by omega⟩
  exact keyI _ (254 * t + 167) 87 (1 * t + 1) 1 254 (by omega) (by omega) (by omega)

theorem mod_440_301 (n : Nat) (hn : 2 ≤ n) (h : n % 440 = 301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 440 * t + 301 := ⟨n / 440, by omega⟩
  exact keyI _ 8 11 1 (19 * t + 13) 19 (by omega) (by omega) (by omega)

theorem mod_440_421 (n : Nat) (hn : 2 ≤ n) (h : n % 440 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 440 * t + 421 := ⟨n / 440, by omega⟩
  exact keyI _ (1019 * t + 975) 44 (1 * t + 1) 2 1019 (by omega) (by omega) (by omega)

theorem mod_465_166 (n : Nat) (hn : 2 ≤ n) (h : n % 465 = 166) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 465 * t + 166 := ⟨n / 465, by omega⟩
  exact keyI _ (14 * t + 5) 93 (1 * t + 7) 1 14 (by omega) (by omega) (by omega)

theorem mod_465_451 (n : Nat) (hn : 2 ≤ n) (h : n % 465 = 451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 465 * t + 451 := ⟨n / 465, by omega⟩
  exact keyI _ (3089 * t + 2996) 93 (1 * t + 1) 1 3089 (by omega) (by omega) (by omega)

theorem mod_470_211 (n : Nat) (hn : 2 ≤ n) (h : n % 470 = 211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 470 * t + 211 := ⟨n / 470, by omega⟩
  exact keyI _ 2 47 1 (49 * t + 22) 49 (by omega) (by omega) (by omega)

theorem mod_470_261 (n : Nat) (hn : 2 ≤ n) (h : n % 470 = 261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 470 * t + 261 := ⟨n / 470, by omega⟩
  exact keyI _ (9 * t + 5) 94 (1 * t + 11) 1 9 (by omega) (by omega) (by omega)

theorem mod_470_461 (n : Nat) (hn : 2 ≤ n) (h : n % 470 = 461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 470 * t + 461 := ⟨n / 470, by omega⟩
  exact keyI _ (4909 * t + 4815) 94 (1 * t + 1) 1 4909 (by omega) (by omega) (by omega)

theorem mod_475_296 (n : Nat) (hn : 2 ≤ n) (h : n % 475 = 296) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 475 * t + 296 := ⟨n / 475, by omega⟩
  exact keyI _ (69 * t + 43) 95 (1 * t + 2) 1 69 (by omega) (by omega) (by omega)

theorem mod_475_406 (n : Nat) (hn : 2 ≤ n) (h : n % 475 = 406) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 475 * t + 406 := ⟨n / 475, by omega⟩
  exact keyI _ (654 * t + 559) 95 (1 * t + 1) 1 654 (by omega) (by omega) (by omega)

theorem mod_490_211 (n : Nat) (hn : 2 ≤ n) (h : n % 490 = 211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 490 * t + 211 := ⟨n / 490, by omega⟩
  exact key _ (98 * t + 52) 49 (490 * t * t + 471 * t + 112) 2 ((49 * t + 26) * (490 * t + 211)) ((490 * t + 211) * (49 * t + 26)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_510_211 (n : Nat) (hn : 2 ≤ n) (h : n % 510 = 211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 510 * t + 211 := ⟨n / 510, by omega⟩
  exact keyI _ (29 * t + 12) 17 (1 * t + 1) 6 29 (by omega) (by omega) (by omega)

theorem mod_510_481 (n : Nat) (hn : 2 ≤ n) (h : n % 510 = 481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 510 * t + 481 := ⟨n / 510, by omega⟩
  exact keyI _ (299 * t + 282) 17 (1 * t + 1) 6 299 (by omega) (by omega) (by omega)

theorem mod_539_449 (n : Nat) (hn : 2 ≤ n) (h : n % 539 = 449) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 539 * t + 449 := ⟨n / 539, by omega⟩
  exact keyII _ (6 * t + 5) 1 6 18 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_539_533 (n : Nat) (hn : 2 ≤ n) (h : n % 539 = 533) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 539 * t + 533 := ⟨n / 539, by omega⟩
  exact keyII _ (1 * t + 1) 6 1 18 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_550_81 (n : Nat) (hn : 2 ≤ n) (h : n % 550 = 81) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 550 * t + 81 := ⟨n / 550, by omega⟩
  exact keyI _ (129 * t + 19) 110 (1 * t + 1) 1 129 (by omega) (by omega) (by omega)

theorem mod_550_421 (n : Nat) (hn : 2 ≤ n) (h : n % 550 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 550 * t + 421 := ⟨n / 550, by omega⟩
  exact keyI _ (469 * t + 359) 110 (1 * t + 1) 1 469 (by omega) (by omega) (by omega)

theorem mod_550_521 (n : Nat) (hn : 2 ≤ n) (h : n % 550 = 521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 550 * t + 521 := ⟨n / 550, by omega⟩
  exact keyI _ 2 55 3 (19 * t + 18) 19 (by omega) (by omega) (by omega)

theorem mod_550_531 (n : Nat) (hn : 2 ≤ n) (h : n % 550 = 531) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 550 * t + 531 := ⟨n / 550, by omega⟩
  exact keyI _ (29 * t + 28) 1 (1 * t + 1) 110 29 (by omega) (by omega) (by omega)

theorem mod_574_225 (n : Nat) (hn : 2 ≤ n) (h : n % 574 = 225) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 574 * t + 225 := ⟨n / 574, by omega⟩
  exact keyII _ (5 * t + 2) 23 5 1 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_574_449 (n : Nat) (hn : 2 ≤ n) (h : n % 574 = 449) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 574 * t + 449 := ⟨n / 574, by omega⟩
  exact keyII _ (23 * t + 18) 5 23 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_594_559 (n : Nat) (hn : 2 ≤ n) (h : n % 594 = 559) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 594 * t + 559 := ⟨n / 594, by omega⟩
  exact keyII _ (17 * t + 16) 1 17 7 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_594_577 (n : Nat) (hn : 2 ≤ n) (h : n % 594 = 577) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 594 * t + 577 := ⟨n / 594, by omega⟩
  exact keyII _ (1 * t + 1) 17 1 7 (1 * t + 18) (by omega) (by omega) (by omega)

theorem mod_629_205 (n : Nat) (hn : 2 ≤ n) (h : n % 629 = 205) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 629 * t + 205 := ⟨n / 629, by omega⟩
  exact keyII _ (3 * t + 1) 14 3 3 (1 * t + 5) (by omega) (by omega) (by omega)

theorem mod_629_494 (n : Nat) (hn : 2 ≤ n) (h : n % 629 = 494) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 629 * t + 494 := ⟨n / 629, by omega⟩
  exact keyII _ (14 * t + 11) 3 14 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_645_181 (n : Nat) (hn : 2 ≤ n) (h : n % 645 = 181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 645 * t + 181 := ⟨n / 645, by omega⟩
  exact key _ (129 * t + 62) 129 (645 * t * t + 491 * t + 87) 1 ((129 * t + 62) * (645 * t + 181)) ((645 * t + 181) * (129 * t + 62)) 1
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_690_421 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 421 := ⟨n / 690, by omega⟩
  exact keyI _ (59 * t + 36) 23 (1 * t + 1) 6 59 (by omega) (by omega) (by omega)

theorem mod_690_631 (n : Nat) (hn : 2 ≤ n) (h : n % 690 = 631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 690 * t + 631 := ⟨n / 690, by omega⟩
  exact keyI _ (269 * t + 246) 23 (1 * t + 1) 6 269 (by omega) (by omega) (by omega)

theorem mod_725_196 (n : Nat) (hn : 2 ≤ n) (h : n % 725 = 196) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 725 * t + 196 := ⟨n / 725, by omega⟩
  exact key _ (145 * t + 45) 29 (725 * t * t + 421 * t + 61) 5 ((29 * t + 9) * (725 * t + 196)) ((725 * t + 196) * (29 * t + 9)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_725_321 (n : Nat) (hn : 2 ≤ n) (h : n % 725 = 321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 725 * t + 321 := ⟨n / 725, by omega⟩
  exact key _ (145 * t + 70) 29 (725 * t * t + 671 * t + 155) 1 ((29 * t + 14) * (725 * t + 321)) ((725 * t + 321) * (145 * t + 70)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_760_581 (n : Nat) (hn : 2 ≤ n) (h : n % 760 = 581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 760 * t + 581 := ⟨n / 760, by omega⟩
  exact key _ (152 * t + 120) 19 (40 * t + 31) (1 * (760 * t + 581)) 8 (152 * t + 120) ((760 * t + 581) * (19 * t + 15))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_774_613 (n : Nat) (hn : 2 ≤ n) (h : n % 774 = 613) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 774 * t + 613 := ⟨n / 774, by omega⟩
  exact keyII _ (5 * t + 4) 31 5 1 (1 * t + 7) (by omega) (by omega) (by omega)

theorem mod_774_649 (n : Nat) (hn : 2 ≤ n) (h : n % 774 = 649) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 774 * t + 649 := ⟨n / 774, by omega⟩
  exact keyII _ (31 * t + 26) 5 31 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_779_59 (n : Nat) (hn : 2 ≤ n) (h : n % 779 = 59) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 779 * t + 59 := ⟨n / 779, by omega⟩
  exact keyII _ (13 * t + 1) 12 13 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_779_539 (n : Nat) (hn : 2 ≤ n) (h : n % 779 = 539) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 779 * t + 539 := ⟨n / 779, by omega⟩
  exact keyII _ (13 * t + 9) 4 13 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_779_581 (n : Nat) (hn : 2 ≤ n) (h : n % 779 = 581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 779 * t + 581 := ⟨n / 779, by omega⟩
  exact keyII _ (4 * t + 3) 13 4 3 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_779_713 (n : Nat) (hn : 2 ≤ n) (h : n % 779 = 713) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 779 * t + 713 := ⟨n / 779, by omega⟩
  exact keyII _ (12 * t + 11) 13 12 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_799_749 (n : Nat) (hn : 2 ≤ n) (h : n % 799 = 749) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 799 * t + 749 := ⟨n / 799, by omega⟩
  exact keyII _ (16 * t + 15) 1 16 10 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_799_783 (n : Nat) (hn : 2 ≤ n) (h : n % 799 = 783) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 799 * t + 783 := ⟨n / 799, by omega⟩
  exact keyII _ (1 * t + 1) 16 1 10 (1 * t + 17) (by omega) (by omega) (by omega)

theorem mod_820_561 (n : Nat) (hn : 2 ≤ n) (h : n % 820 = 561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 820 * t + 561 := ⟨n / 820, by omega⟩
  exact keyI _ (19 * t + 13) 82 (1 * t + 5) 2 19 (by omega) (by omega) (by omega)

theorem mod_820_801 (n : Nat) (hn : 2 ≤ n) (h : n % 820 = 801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 820 * t + 801 := ⟨n / 820, by omega⟩
  exact keyI _ (3539 * t + 3457) 82 (1 * t + 1) 2 3539 (by omega) (by omega) (by omega)

theorem mod_870_331 (n : Nat) (hn : 2 ≤ n) (h : n % 870 = 331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 870 * t + 331 := ⟨n / 870, by omega⟩
  exact key _ (174 * t + 72) 29 (870 * t * t + 691 * t + 137) 1 ((29 * t + 12) * (870 * t + 331)) ((870 * t + 331) * (174 * t + 72)) 6
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_870_481 (n : Nat) (hn : 2 ≤ n) (h : n % 870 = 481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 870 * t + 481 := ⟨n / 870, by omega⟩
  exact key _ (174 * t + 102) 29 (870 * t * t + 991 * t + 282) 1 ((29 * t + 17) * (870 * t + 481)) ((870 * t + 481) * (174 * t + 102)) 6
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_899_224 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 224) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 224 := ⟨n / 899, by omega⟩
  exact keyII _ (4 * t + 1) 3 4 15 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_899_356 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 356) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 356 := ⟨n / 899, by omega⟩
  exact keyII _ (5 * t + 2) 18 5 2 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_899_494 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 494) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 494 := ⟨n / 899, by omega⟩
  exact keyII _ (20 * t + 11) 9 20 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_899_499 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 499) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 499 := ⟨n / 899, by omega⟩
  exact keyII _ (9 * t + 5) 4 9 5 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_899_524 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 524) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 524 := ⟨n / 899, by omega⟩
  exact keyII _ (12 * t + 7) 5 12 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_899_537 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 537) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 537 := ⟨n / 899, by omega⟩
  exact keyII _ (5 * t + 3) 12 5 3 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_899_598 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 598) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 598 := ⟨n / 899, by omega⟩
  exact keyII _ (3 * t + 2) 4 3 15 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_899_649 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 649) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 649 := ⟨n / 899, by omega⟩
  exact keyII _ (18 * t + 13) 5 18 2 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_899_672 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 672) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 672 := ⟨n / 899, by omega⟩
  exact keyII _ (4 * t + 3) 9 4 5 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_899_697 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 697) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 697 := ⟨n / 899, by omega⟩
  exact keyII _ (9 * t + 7) 20 9 1 (1 * t + 3) (by omega) (by omega) (by omega)

theorem mod_899_718 (n : Nat) (hn : 2 ≤ n) (h : n % 899 = 718) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 899 * t + 718 := ⟨n / 899, by omega⟩
  exact keyII _ (5 * t + 4) 6 5 6 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_950_581 (n : Nat) (hn : 2 ≤ n) (h : n % 950 = 581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 950 * t + 581 := ⟨n / 950, by omega⟩
  exact key _ (190 * t + 120) 19 (950 * t * t + 1181 * t + 367) 1 ((19 * t + 12) * (950 * t + 581)) ((950 * t + 581) * (190 * t + 120)) 10
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_989_326 (n : Nat) (hn : 2 ≤ n) (h : n % 989 = 326) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 989 * t + 326 := ⟨n / 989, by omega⟩
  exact keyII _ (3 * t + 1) 11 3 6 (1 * t + 4) (by omega) (by omega) (by omega)

theorem mod_989_489 (n : Nat) (hn : 2 ≤ n) (h : n % 989 = 489) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 989 * t + 489 := ⟨n / 989, by omega⟩
  exact keyII _ (2 * t + 1) 11 2 9 (1 * t + 6) (by omega) (by omega) (by omega)

theorem mod_989_719 (n : Nat) (hn : 2 ≤ n) (h : n % 989 = 719) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 989 * t + 719 := ⟨n / 989, by omega⟩
  exact keyII _ (11 * t + 8) 3 11 6 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_989_809 (n : Nat) (hn : 2 ≤ n) (h : n % 989 = 809) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 989 * t + 809 := ⟨n / 989, by omega⟩
  exact keyII _ (11 * t + 9) 2 11 9 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_999_199 (n : Nat) (hn : 2 ≤ n) (h : n % 999 = 199) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 999 * t + 199 := ⟨n / 999, by omega⟩
  exact keyII _ (5 * t + 1) 4 5 10 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_999_487 (n : Nat) (hn : 2 ≤ n) (h : n % 999 = 487) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 999 * t + 487 := ⟨n / 999, by omega⟩
  exact keyII _ (2 * t + 1) 25 2 4 (1 * t + 13) (by omega) (by omega) (by omega)

theorem mod_999_748 (n : Nat) (hn : 2 ≤ n) (h : n % 999 = 748) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 999 * t + 748 := ⟨n / 999, by omega⟩
  exact keyII _ (4 * t + 3) 5 4 10 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_999_919 (n : Nat) (hn : 2 ≤ n) (h : n % 999 = 919) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 999 * t + 919 := ⟨n / 999, by omega⟩
  exact keyII _ (25 * t + 23) 2 25 4 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1034_989 (n : Nat) (hn : 2 ≤ n) (h : n % 1034 = 989) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1034 * t + 989 := ⟨n / 1034, by omega⟩
  exact keyII _ (23 * t + 22) 1 23 9 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1034_1011 (n : Nat) (hn : 2 ≤ n) (h : n % 1034 = 1011) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1034 * t + 1011 := ⟨n / 1034, by omega⟩
  exact keyII _ (1 * t + 1) 23 1 9 (1 * t + 24) (by omega) (by omega) (by omega)

theorem mod_1110_361 (n : Nat) (hn : 2 ≤ n) (h : n % 1110 = 361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1110 * t + 361 := ⟨n / 1110, by omega⟩
  exact keyI _ (329 * t + 107) 222 (1 * t + 1) 1 329 (by omega) (by omega) (by omega)

theorem mod_1110_781 (n : Nat) (hn : 2 ≤ n) (h : n % 1110 = 781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1110 * t + 781 := ⟨n / 1110, by omega⟩
  exact keyI _ (749 * t + 527) 222 (1 * t + 1) 1 749 (by omega) (by omega) (by omega)

theorem mod_1189_209 (n : Nat) (hn : 2 ≤ n) (h : n % 1189 = 209) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1189 * t + 209 := ⟨n / 1189, by omega⟩
  exact keyII _ (17 * t + 3) 14 17 1 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1189_933 (n : Nat) (hn : 2 ≤ n) (h : n % 1189 = 933) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1189 * t + 933 := ⟨n / 1189, by omega⟩
  exact keyII _ (14 * t + 11) 17 14 1 (1 * t + 2) (by omega) (by omega) (by omega)

theorem mod_1190_421 (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1190 * t + 421 := ⟨n / 1190, by omega⟩
  exact key _ (238 * t + 91) 34 (1190 * t * t + 876 * t + 161) 1 ((34 * t + 13) * (1190 * t + 421)) ((1190 * t + 421) * (238 * t + 91)) 7
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1190_701 (n : Nat) (hn : 2 ≤ n) (h : n % 1190 = 701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1190 * t + 701 := ⟨n / 1190, by omega⟩
  exact key _ (238 * t + 147) 34 (1190 * t * t + 1436 * t + 433) 1 ((34 * t + 21) * (1190 * t + 701)) ((1190 * t + 701) * (238 * t + 147)) 7
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1225_526 (n : Nat) (hn : 2 ≤ n) (h : n % 1225 = 526) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1225 * t + 526 := ⟨n / 1225, by omega⟩
  exact key _ (245 * t + 115) 49 (1225 * t * t + 1101 * t + 247) 5 ((49 * t + 23) * (1225 * t + 526)) ((1225 * t + 526) * (49 * t + 23)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1230_721 (n : Nat) (hn : 2 ≤ n) (h : n % 1230 = 721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1230 * t + 721 := ⟨n / 1230, by omega⟩
  exact keyI _ (29 * t + 17) 41 (1 * t + 2) 6 29 (by omega) (by omega) (by omega)

theorem mod_1230_1201 (n : Nat) (hn : 2 ≤ n) (h : n % 1230 = 1201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1230 * t + 1201 := ⟨n / 1230, by omega⟩
  exact keyI _ (1739 * t + 1698) 41 (1 * t + 1) 6 1739 (by omega) (by omega) (by omega)

theorem mod_1240_381 (n : Nat) (hn : 2 ≤ n) (h : n % 1240 = 381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1240 * t + 381 := ⟨n / 1240, by omega⟩
  exact keyI _ (179 * t + 55) 124 (1 * t + 1) 2 179 (by omega) (by omega) (by omega)

theorem mod_1240_1061 (n : Nat) (hn : 2 ≤ n) (h : n % 1240 = 1061) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1240 * t + 1061 := ⟨n / 1240, by omega⟩
  exact keyI _ (859 * t + 735) 124 (1 * t + 1) 2 859 (by omega) (by omega) (by omega)

theorem mod_1290_61 (n : Nat) (hn : 2 ≤ n) (h : n % 1290 = 61) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1290 * t + 61 := ⟨n / 1290, by omega⟩
  exact key _ (258 * t + 38) 129 (1290 * t * t + 251 * t + 9) 2 ((129 * t + 19) * (1290 * t + 61)) ((1290 * t + 61) * (129 * t + 19)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1290_541 (n : Nat) (hn : 2 ≤ n) (h : n % 1290 = 541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1290 * t + 541 := ⟨n / 1290, by omega⟩
  exact key _ (258 * t + 134) 129 (1290 * t * t + 1211 * t + 281) 2 ((129 * t + 67) * (1290 * t + 541)) ((1290 * t + 541) * (129 * t + 67)) 2
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1290_1261 (n : Nat) (hn : 2 ≤ n) (h : n % 1290 = 1261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1290 * t + 1261 := ⟨n / 1290, by omega⟩
  exact keyI _ 3 86 1 (89 * t + 87) 89 (by omega) (by omega) (by omega)

theorem mod_1320_1021 (n : Nat) (hn : 2 ≤ n) (h : n % 1320 = 1021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1320 * t + 1021 := ⟨n / 1320, by omega⟩
  exact key _ (264 * t + 209) 24 (605 * t + 468) 1 (11 * (1320 * t + 1021)) ((1320 * t + 1021) * (264 * t + 209)) (24 * t + 19)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1350_721 (n : Nat) (hn : 2 ≤ n) (h : n % 1350 = 721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1350 * t + 721 := ⟨n / 1350, by omega⟩
  exact key _ (270 * t + 155) 54 (1350 * t * t + 1496 * t + 414) 5 ((54 * t + 31) * (1350 * t + 721)) ((1350 * t + 721) * (54 * t + 31)) 5
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1350_1171 (n : Nat) (hn : 2 ≤ n) (h : n % 1350 = 1171) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1350 * t + 1171 := ⟨n / 1350, by omega⟩
  exact key _ (270 * t + 245) 54 (1 * t + 1) 5 (54 * t + 49) ((1350 * t + 1171) * (54 * t + 49)) (5 * (1350 * t + 1171))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_1394_919 (n : Nat) (hn : 2 ≤ n) (h : n % 1394 = 919) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1394 * t + 919 := ⟨n / 1394, by omega⟩
  exact keyII _ (3 * t + 2) 31 3 3 (1 * t + 11) (by omega) (by omega) (by omega)

theorem mod_1394_1259 (n : Nat) (hn : 2 ≤ n) (h : n % 1394 = 1259) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1394 * t + 1259 := ⟨n / 1394, by omega⟩
  exact keyII _ (31 * t + 28) 3 31 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_1449_568 (n : Nat) (hn : 2 ≤ n) (h : n % 1449 = 568) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 1449 * t + 568 := ⟨n / 1449, by omega⟩
  exact keyII _ (5 * t + 2) 58 5 1 (1 * t + 12) (by omega) (by omega) (by omega)

end FiveOverN
