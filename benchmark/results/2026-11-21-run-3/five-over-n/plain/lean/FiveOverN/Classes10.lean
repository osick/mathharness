import FiveOverN.Key

namespace FiveOverN

theorem mod_191290_13991 (n : Nat) (hn : 2 ≤ n) (h : n % 191290 = 13991) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191290 * t + 13991 := ⟨n / 191290, by omega⟩
  exact key _ (38258 * t + 3146) 1739 (2420 * t + 177) 1 (22 * (191290 * t + 13991)) ((191290 * t + 13991) * (38258 * t + 3146)) (1739 * t + 143)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_191290_152681 (n : Nat) (hn : 2 ≤ n) (h : n % 191290 = 152681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191290 * t + 152681 := ⟨n / 191290, by omega⟩
  exact keyI _ 1 38258 351 (109 * t + 87) 109 (by omega) (by omega) (by omega)

theorem mod_191290_189331 (n : Nat) (hn : 2 ≤ n) (h : n % 191290 = 189331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191290 * t + 189331 := ⟨n / 191290, by omega⟩
  exact key _ (38258 * t + 38214) 1739 (1 * t + 1) 2 (1739 * t + 1737) ((191290 * t + 189331) * (19129 * t + 19107)) (22 * (191290 * t + 189331))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_191290_191181 (n : Nat) (hn : 2 ≤ n) (h : n % 191290 = 191181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191290 * t + 191181 := ⟨n / 191290, by omega⟩
  exact key _ (38258 * t + 38258) 109 (351) 1 38258 ((191290 * t + 191181) * (38258 * t + 38258)) ((191290 * t + 191181) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_191400_147181 (n : Nat) (hn : 2 ≤ n) (h : n % 191400 = 147181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191400 * t + 147181 := ⟨n / 191400, by omega⟩
  exact keyI _ (8579 * t + 6597) 19140 (1 * t + 3) 2 8579 (by omega) (by omega) (by omega)

theorem mod_191400_182821 (n : Nat) (hn : 2 ≤ n) (h : n % 191400 = 182821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191400 * t + 182821 := ⟨n / 191400, by omega⟩
  exact keyI _ (427019 * t + 407879) 19140 (1 * t + 1) 2 427019 (by omega) (by omega) (by omega)

theorem mod_191675_128776 (n : Nat) (hn : 2 ≤ n) (h : n % 191675 = 128776) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191675 * t + 128776 := ⟨n / 191675, by omega⟩
  exact keyI _ (2124 * t + 1427) 697 (1 * t + 1) 55 2124 (by omega) (by omega) (by omega)

theorem mod_191675_189551 (n : Nat) (hn : 2 ≤ n) (h : n % 191675 = 189551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 191675 * t + 189551 := ⟨n / 191675, by omega⟩
  exact keyI _ (62899 * t + 62202) 697 (1 * t + 1) 55 62899 (by omega) (by omega) (by omega)

theorem mod_193545_79561 (n : Nat) (hn : 2 ≤ n) (h : n % 193545 = 79561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 193545 * t + 79561 := ⟨n / 193545, by omega⟩
  exact keyI _ 17 2277 1 (2294 * t + 943) 2294 (by omega) (by omega) (by omega)

theorem mod_193930_193821 (n : Nat) (hn : 2 ≤ n) (h : n % 193930 = 193821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 193930 * t + 193821 := ⟨n / 193930, by omega⟩
  exact keyI _ (153009 * t + 152923) 86 (1 * t + 1) 451 153009 (by omega) (by omega) (by omega)

theorem mod_194990_84831 (n : Nat) (hn : 2 ≤ n) (h : n % 194990 = 84831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 194990 * t + 84831 := ⟨n / 194990, by omega⟩
  exact key _ (38998 * t + 17425) 2294 (194990 * t * t + 171956 * t + 37904) 1 ((2294 * t + 1025) * (194990 * t + 84831)) ((194990 * t + 84831) * (38998 * t + 17425)) 17
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_194990_147731 (n : Nat) (hn : 2 ≤ n) (h : n % 194990 = 147731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 194990 * t + 147731 := ⟨n / 194990, by omega⟩
  exact key _ (38998 * t + 30005) 2294 (194990 * t * t + 297756 * t + 113664) 1 ((2294 * t + 1765) * (194990 * t + 147731)) ((194990 * t + 147731) * (38998 * t + 30005)) 17
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_196695_127846 (n : Nat) (hn : 2 ≤ n) (h : n % 196695 = 127846) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 196695 * t + 127846 := ⟨n / 196695, by omega⟩
  exact key _ (39339 * t + 25823) 1269 (196695 * t * t + 256961 * t + 83921) 31 ((1269 * t + 833) * (196695 * t + 127846)) ((196695 * t + 127846) * (1269 * t + 833)) 31
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_200079_150049 (n : Nat) (hn : 2 ≤ n) (h : n % 200079 = 150049) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 200079 * t + 150049 := ⟨n / 200079, by omega⟩
  exact keyII _ (4 * t + 3) 41 4 244 (1 * t + 11) (by omega) (by omega) (by omega)

theorem mod_202130_34851 (n : Nat) (hn : 2 ≤ n) (h : n % 202130 = 34851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 202130 * t + 34851 := ⟨n / 202130, by omega⟩
  exact key _ (40426 * t + 7208) 1189 (202130 * t * t + 70891 * t + 6214) 34 ((1189 * t + 212) * (202130 * t + 34851)) ((202130 * t + 34851) * (1189 * t + 212)) 34
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_202130_74291 (n : Nat) (hn : 2 ≤ n) (h : n % 202130 = 74291) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 202130 * t + 74291 := ⟨n / 202130, by omega⟩
  exact key _ (40426 * t + 15096) 1189 (202130 * t * t + 149771 * t + 27742) 34 ((1189 * t + 444) * (202130 * t + 74291)) ((202130 * t + 74291) * (1189 * t + 444)) 34
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_202335_169261 (n : Nat) (hn : 2 ≤ n) (h : n % 202335 = 169261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 202335 * t + 169261 := ⟨n / 202335, by omega⟩
  exact keyI _ (104 * t + 87) 329 (1 * t + 4) 123 104 (by omega) (by omega) (by omega)

theorem mod_202335_202231 (n : Nat) (hn : 2 ≤ n) (h : n % 202335 = 202231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 202335 * t + 202231 := ⟨n / 202335, by omega⟩
  exact keyI _ (640079 * t + 639750) 329 (1 * t + 1) 123 640079 (by omega) (by omega) (by omega)

theorem mod_202540_94641 (n : Nat) (hn : 2 ≤ n) (h : n % 202540 = 94641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 202540 * t + 94641 := ⟨n / 202540, by omega⟩
  exact key _ (40508 * t + 19084) 779 (202540 * t * t + 190061 * t + 44587) 26 ((779 * t + 367) * (202540 * t + 94641)) ((202540 * t + 94641) * (1558 * t + 734)) 52
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_203870_37051 (n : Nat) (hn : 2 ≤ n) (h : n % 203870 = 37051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 203870 * t + 37051 := ⟨n / 203870, by omega⟩
  exact keyI _ 37 1102 1 (1139 * t + 207) 1139 (by omega) (by omega) (by omega)

theorem mod_204450_61501 (n : Nat) (hn : 2 ≤ n) (h : n % 204450 = 61501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 204450 * t + 61501 := ⟨n / 204450, by omega⟩
  exact keyI _ (15149 * t + 4557) 40890 (1 * t + 3) 1 15149 (by omega) (by omega) (by omega)

theorem mod_204450_189301 (n : Nat) (hn : 2 ≤ n) (h : n % 204450 = 189301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 204450 * t + 189301 := ⟨n / 204450, by omega⟩
  exact keyI _ (551849 * t + 510959) 40890 (1 * t + 1) 1 551849 (by omega) (by omega) (by omega)

theorem mod_205755_140056 (n : Nat) (hn : 2 ≤ n) (h : n % 205755 = 140056) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 205755 * t + 140056 := ⟨n / 205755, by omega⟩
  exact keyI _ (404 * t + 275) 129 (1 * t + 1) 319 404 (by omega) (by omega) (by omega)

theorem mod_205755_205351 (n : Nat) (hn : 2 ≤ n) (h : n % 205755 = 205351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 205755 * t + 205351 := ⟨n / 205755, by omega⟩
  exact keyI _ (65699 * t + 65570) 129 (1 * t + 1) 319 65699 (by omega) (by omega) (by omega)

theorem mod_206460_143641 (n : Nat) (hn : 2 ≤ n) (h : n % 206460 = 143641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 206460 * t + 143641 := ⟨n / 206460, by omega⟩
  exact keyI _ (539 * t + 375) 20646 (1 * t + 39) 2 539 (by omega) (by omega) (by omega)

theorem mod_208680_82141 (n : Nat) (hn : 2 ≤ n) (h : n % 208680 = 82141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 208680 * t + 82141 := ⟨n / 208680, by omega⟩
  exact key _ (41736 * t + 16776) 1739 (208680 * t * t + 166021 * t + 33017) 4 ((1739 * t + 699) * (208680 * t + 82141)) ((208680 * t + 82141) * (10434 * t + 4194)) 24
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_209715_35281 (n : Nat) (hn : 2 ≤ n) (h : n % 209715 = 35281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 209715 * t + 35281 := ⟨n / 209715, by omega⟩
  exact keyI _ 41 1023 1 (1064 * t + 179) 1064 (by omega) (by omega) (by omega)

theorem mod_209715_208411 (n : Nat) (hn : 2 ≤ n) (h : n % 209715 = 208411) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 209715 * t + 208411 := ⟨n / 209715, by omega⟩
  exact key _ (41943 * t + 41943) 1304 (1) 33 1271 ((209715 * t + 208411) * (1271 * t + 1271)) ((209715 * t + 208411) * (33 * t + 33))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_209715_208651 (n : Nat) (hn : 2 ≤ n) (h : n % 209715 = 208651) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 209715 * t + 208651 := ⟨n / 209715, by omega⟩
  exact key _ (41943 * t + 41943) 1064 (1) 41 1023 ((209715 * t + 208651) * (1023 * t + 1023)) ((209715 * t + 208651) * (41 * t + 41))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_211265_40476 (n : Nat) (hn : 2 ≤ n) (h : n % 211265 = 40476) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211265 * t + 40476 := ⟨n / 211265, by omega⟩
  exact keyI _ (214 * t + 41) 1457 (1 * t + 7) 29 214 (by omega) (by omega) (by omega)

theorem mod_211265_211051 (n : Nat) (hn : 2 ≤ n) (h : n % 211265 = 211051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211265 * t + 211051 := ⟨n / 211265, by omega⟩
  exact keyI _ (1438379 * t + 1436922) 1457 (1 * t + 1) 29 1438379 (by omega) (by omega) (by omega)

theorem mod_211560_42661 (n : Nat) (hn : 2 ≤ n) (h : n % 211560 = 42661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211560 * t + 42661 := ⟨n / 211560, by omega⟩
  exact key _ (42312 * t + 8729) 984 (211560 * t * t + 86306 * t + 8801) 1 ((984 * t + 203) * (211560 * t + 42661)) ((211560 * t + 42661) * (42312 * t + 8729)) 43
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_211560_148441 (n : Nat) (hn : 2 ≤ n) (h : n % 211560 = 148441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211560 * t + 148441 := ⟨n / 211560, by omega⟩
  exact key _ (42312 * t + 29885) 984 (211560 * t * t + 297866 * t + 104844) 1 ((984 * t + 695) * (211560 * t + 148441)) ((211560 * t + 148441) * (42312 * t + 29885)) 43
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_211560_208861 (n : Nat) (hn : 2 ≤ n) (h : n % 211560 = 208861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211560 * t + 208861 := ⟨n / 211560, by omega⟩
  exact keyI _ (1019 * t + 1006) 1032 (1 * t + 2) 41 1019 (by omega) (by omega) (by omega)

theorem mod_211560_210361 (n : Nat) (hn : 2 ≤ n) (h : n % 211560 = 210361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211560 * t + 210361 := ⟨n / 211560, by omega⟩
  exact key _ (42312 * t + 42269) 984 (1 * t + 1) 1 (984 * t + 983) ((211560 * t + 210361) * (42312 * t + 42269)) (43 * (211560 * t + 210361))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_211560_210541 (n : Nat) (hn : 2 ≤ n) (h : n % 211560 = 210541) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211560 * t + 210541 := ⟨n / 211560, by omega⟩
  exact keyI _ (214259 * t + 213227) 1032 (1 * t + 1) 41 214259 (by omega) (by omega) (by omega)

theorem mod_211970_13051 (n : Nat) (hn : 2 ≤ n) (h : n % 211970 = 13051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211970 * t + 13051 := ⟨n / 211970, by omega⟩
  exact keyI _ 22 1927 1 (1949 * t + 120) 1949 (by omega) (by omega) (by omega)

theorem mod_211970_54451 (n : Nat) (hn : 2 ≤ n) (h : n % 211970 = 54451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211970 * t + 54451 := ⟨n / 211970, by omega⟩
  exact keyI _ (109 * t + 28) 517 (1 * t + 5) 82 109 (by omega) (by omega) (by omega)

theorem mod_211970_210021 (n : Nat) (hn : 2 ≤ n) (h : n % 211970 = 210021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211970 * t + 210021 := ⟨n / 211970, by omega⟩
  exact key _ (42394 * t + 42394) 1949 (1) 22 1927 ((211970 * t + 210021) * (1927 * t + 1927)) ((211970 * t + 210021) * (22 * t + 22))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_211970_211861 (n : Nat) (hn : 2 ≤ n) (h : n % 211970 = 211861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 211970 * t + 211861 := ⟨n / 211970, by omega⟩
  exact keyI _ (1005399 * t + 1004882) 517 (1 * t + 1) 82 1005399 (by omega) (by omega) (by omega)

theorem mod_212420_210341 (n : Nat) (hn : 2 ≤ n) (h : n % 212420 = 210341) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 212420 * t + 210341 := ⟨n / 212420, by omega⟩
  exact key _ (42484 * t + 42180) 559 (1 * t + 1) 4 (559 * t + 555) ((212420 * t + 210341) * (10621 * t + 10545)) (76 * (212420 * t + 210341))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_215325_189001 (n : Nat) (hn : 2 ≤ n) (h : n % 215325 = 189001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 215325 * t + 189001 := ⟨n / 215325, by omega⟩
  exact keyI _ (4049 * t + 3554) 495 (1 * t + 1) 87 4049 (by omega) (by omega) (by omega)

theorem mod_215325_211276 (n : Nat) (hn : 2 ≤ n) (h : n % 215325 = 211276) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 215325 * t + 211276 := ⟨n / 215325, by omega⟩
  exact keyI _ (26324 * t + 25829) 495 (1 * t + 1) 87 26324 (by omega) (by omega) (by omega)

theorem mod_217930_125211 (n : Nat) (hn : 2 ≤ n) (h : n % 217930 = 125211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 217930 * t + 125211 := ⟨n / 217930, by omega⟩
  exact key _ (43586 * t + 25160) 589 (217930 * t * t + 251011 * t + 72278) 2 ((589 * t + 340) * (217930 * t + 125211)) ((217930 * t + 125211) * (21793 * t + 12580)) 74
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_217930_216971 (n : Nat) (hn : 2 ≤ n) (h : n % 217930 = 216971) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 217930 * t + 216971 := ⟨n / 217930, by omega⟩
  exact key _ (43586 * t + 43512) 589 (1 * t + 1) 1 (589 * t + 588) ((217930 * t + 216971) * (43586 * t + 43512)) (74 * (217930 * t + 216971))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_218550_179431 (n : Nat) (hn : 2 ≤ n) (h : n % 218550 = 179431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 218550 * t + 179431 := ⟨n / 218550, by omega⟩
  exact keyI _ (6179 * t + 5073) 7285 (1 * t + 2) 6 6179 (by omega) (by omega) (by omega)

theorem mod_218550_212371 (n : Nat) (hn : 2 ≤ n) (h : n % 218550 = 212371) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 218550 * t + 212371 := ⟨n / 218550, by omega⟩
  exact keyI _ (257669 * t + 250384) 7285 (1 * t + 1) 6 257669 (by omega) (by omega) (by omega)

theorem mod_220150_199921 (n : Nat) (hn : 2 ≤ n) (h : n % 220150 = 199921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 220150 * t + 199921 := ⟨n / 220150, by omega⟩
  exact key _ (44030 * t + 40110) 629 (220150 * t * t + 400471 * t + 182122) 5 ((629 * t + 573) * (220150 * t + 199921)) ((220150 * t + 199921) * (8806 * t + 8022)) 70
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_220150_205871 (n : Nat) (hn : 2 ≤ n) (h : n % 220150 = 205871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 220150 * t + 205871 := ⟨n / 220150, by omega⟩
  exact key _ (44030 * t + 41300) 629 (3500 * t + 3273) 7 (10 * (220150 * t + 205871)) ((220150 * t + 205871) * (6290 * t + 5900)) (4403 * t + 4130)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_220150_217771 (n : Nat) (hn : 2 ≤ n) (h : n % 220150 = 217771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 220150 * t + 217771 := ⟨n / 220150, by omega⟩
  exact key _ (44030 * t + 43680) 629 (1 * t + 1) 5 (629 * t + 624) ((220150 * t + 217771) * (8806 * t + 8736)) (70 * (220150 * t + 217771))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_224895_214921 (n : Nat) (hn : 2 ≤ n) (h : n % 224895 = 214921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 224895 * t + 214921 := ⟨n / 224895, by omega⟩
  exact key _ (44979 * t + 43802) 4089 (224895 * t * t + 433931 * t + 209297) 11 ((4089 * t + 3982) * (224895 * t + 214921)) ((224895 * t + 214921) * (4089 * t + 3982)) 11
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_227010_164431 (n : Nat) (hn : 2 ≤ n) (h : n % 227010 = 164431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 227010 * t + 164431 := ⟨n / 227010, by omega⟩
  exact key _ (45402 * t + 32900) 69 (227010 * t * t + 328931 * t + 119153) 7 ((69 * t + 50) * (227010 * t + 164431)) ((227010 * t + 164431) * (6486 * t + 4700)) 658
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_227550_39901 (n : Nat) (hn : 2 ≤ n) (h : n % 227550 = 39901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 227550 * t + 39901 := ⟨n / 227550, by omega⟩
  exact key _ (45510 * t + 7995) 74 (378225 * t + 66322) 5 (123 * (227550 * t + 39901)) ((227550 * t + 39901) * (9102 * t + 1599)) (370 * t + 65)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_227850_187321 (n : Nat) (hn : 2 ≤ n) (h : n % 227850 = 187321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 227850 * t + 187321 := ⟨n / 227850, by omega⟩
  exact keyI _ (25619 * t + 21062) 4557 (1 * t + 1) 10 25619 (by omega) (by omega) (by omega)

theorem mod_230010_160141 (n : Nat) (hn : 2 ≤ n) (h : n % 230010 = 160141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 230010 * t + 160141 := ⟨n / 230010, by omega⟩
  exact key _ (46002 * t + 32307) 1394 (5445 * t + 3791) 1 (33 * (230010 * t + 160141)) ((230010 * t + 160141) * (46002 * t + 32307)) (1394 * t + 979)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_230695_154156 (n : Nat) (hn : 2 ≤ n) (h : n % 230695 = 154156) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 230695 * t + 154156 := ⟨n / 230695, by omega⟩
  exact keyI _ 37 1247 6 (214 * t + 143) 214 (by omega) (by omega) (by omega)

theorem mod_232415_161921 (n : Nat) (hn : 2 ≤ n) (h : n % 232415 = 161921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 232415 * t + 161921 := ⟨n / 232415, by omega⟩
  exact keyI _ (3564 * t + 2483) 1081 (1 * t + 1) 43 3564 (by omega) (by omega) (by omega)

theorem mod_232415_228851 (n : Nat) (hn : 2 ≤ n) (h : n % 232415 = 228851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 232415 * t + 228851 := ⟨n / 232415, by omega⟩
  exact keyI _ (70494 * t + 69413) 1081 (1 * t + 1) 43 70494 (by omega) (by omega) (by omega)

theorem mod_235135_179836 (n : Nat) (hn : 2 ≤ n) (h : n % 235135 = 179836) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 235135 * t + 179836 := ⟨n / 235135, by omega⟩
  exact keyI _ (1029 * t + 787) 1271 (1 * t + 2) 37 1029 (by omega) (by omega) (by omega)

theorem mod_235135_234106 (n : Nat) (hn : 2 ≤ n) (h : n % 235135 = 234106) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 235135 * t + 234106 := ⟨n / 235135, by omega⟩
  exact keyI _ (290434 * t + 289163) 1271 (1 * t + 1) 37 290434 (by omega) (by omega) (by omega)

theorem mod_236060_180981 (n : Nat) (hn : 2 ≤ n) (h : n % 236060 = 180981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 236060 * t + 180981 := ⟨n / 236060, by omega⟩
  exact key _ (47212 * t + 36260) 319 (1 * t + 1) 74 (319 * t + 245) ((236060 * t + 180981) * (638 * t + 490)) (148 * (236060 * t + 180981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_238525_183646 (n : Nat) (hn : 2 ≤ n) (h : n % 238525 = 183646) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 238525 * t + 183646 := ⟨n / 238525, by omega⟩
  exact keyI _ (14769 * t + 11371) 47705 (1 * t + 4) 1 14769 (by omega) (by omega) (by omega)

theorem mod_240870_67831 (n : Nat) (hn : 2 ≤ n) (h : n % 240870 = 67831) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 240870 * t + 67831 := ⟨n / 240870, by omega⟩
  exact key _ (48174 * t + 13653) 434 (240870 * t * t + 136096 * t + 19224) 3 ((434 * t + 123) * (240870 * t + 67831)) ((240870 * t + 67831) * (16058 * t + 4551)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_240870_137761 (n : Nat) (hn : 2 ≤ n) (h : n % 240870 = 137761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 240870 * t + 137761 := ⟨n / 240870, by omega⟩
  exact key _ (48174 * t + 27639) 434 (240870 * t * t + 275956 * t + 79038) 3 ((434 * t + 249) * (240870 * t + 137761)) ((240870 * t + 137761) * (16058 * t + 9213)) 111
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_241230_152491 (n : Nat) (hn : 2 ≤ n) (h : n % 241230 = 152491) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 241230 * t + 152491 := ⟨n / 241230, by omega⟩
  exact key _ (48246 * t + 30573) 374 (241230 * t * t + 305356 * t + 96632) 1 ((374 * t + 237) * (241230 * t + 152491)) ((241230 * t + 152491) * (48246 * t + 30573)) 129
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_241230_240211 (n : Nat) (hn : 2 ≤ n) (h : n % 241230 = 240211) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 241230 * t + 240211 := ⟨n / 241230, by omega⟩
  exact key _ (48246 * t + 48117) 374 (1 * t + 1) 1 (374 * t + 373) ((241230 * t + 240211) * (48246 * t + 48117)) (129 * (241230 * t + 240211))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_242730_74161 (n : Nat) (hn : 2 ≤ n) (h : n % 242730 = 74161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 242730 * t + 74161 := ⟨n / 242730, by omega⟩
  exact key _ (48546 * t + 15012) 899 (242730 * t * t + 149221 * t + 22933) 9 ((899 * t + 278) * (242730 * t + 74161)) ((242730 * t + 74161) * (5394 * t + 1668)) 54
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_242730_127891 (n : Nat) (hn : 2 ≤ n) (h : n % 242730 = 127891) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 242730 * t + 127891 := ⟨n / 242730, by omega⟩
  exact key _ (48546 * t + 25758) 899 (7290 * t + 3841) 2 (27 * (242730 * t + 127891)) ((242730 * t + 127891) * (24273 * t + 12879)) (1798 * t + 954)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_242730_174601 (n : Nat) (hn : 2 ≤ n) (h : n % 242730 = 174601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 242730 * t + 174601 := ⟨n / 242730, by omega⟩
  exact key _ (48546 * t + 35100) 899 (242730 * t * t + 350101 * t + 126241) 9 ((899 * t + 650) * (242730 * t + 174601)) ((242730 * t + 174601) * (5394 * t + 3900)) 54
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_242730_229681 (n : Nat) (hn : 2 ≤ n) (h : n % 242730 = 229681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 242730 * t + 229681 := ⟨n / 242730, by omega⟩
  exact key _ (48546 * t + 46116) 899 (540 * t + 511) 27 (2 * (242730 * t + 229681)) ((242730 * t + 229681) * (1798 * t + 1708)) (24273 * t + 23058)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_246605_244511 (n : Nat) (hn : 2 ≤ n) (h : n % 246605 = 244511) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 246605 * t + 244511 := ⟨n / 246605, by omega⟩
  exact keyI _ (5064 * t + 5021) 43 (1 * t + 1) 1147 5064 (by omega) (by omega) (by omega)

theorem mod_249690_147631 (n : Nat) (hn : 2 ≤ n) (h : n % 249690 = 147631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 249690 * t + 147631 := ⟨n / 249690, by omega⟩
  exact key _ (49938 * t + 29561) 174 (249690 * t * t + 295436 * t + 87391) 41 ((174 * t + 103) * (249690 * t + 147631)) ((249690 * t + 147631) * (1218 * t + 721)) 287
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_249690_190681 (n : Nat) (hn : 2 ≤ n) (h : n % 249690 = 190681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 249690 * t + 190681 := ⟨n / 249690, by omega⟩
  exact key _ (49938 * t + 38171) 174 (1 * t + 1) 41 (174 * t + 133) ((249690 * t + 190681) * (1218 * t + 931)) (287 * (249690 * t + 190681))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_253270_76381 (n : Nat) (hn : 2 ≤ n) (h : n % 253270 = 76381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 253270 * t + 76381 := ⟨n / 253270, by omega⟩
  exact keyI _ (3989 * t + 1203) 50654 (1 * t + 13) 1 3989 (by omega) (by omega) (by omega)

theorem mod_253270_86271 (n : Nat) (hn : 2 ≤ n) (h : n % 253270 = 86271) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 253270 * t + 86271 := ⟨n / 253270, by omega⟩
  exact key _ (50654 * t + 17372) 589 (253270 * t * t + 173131 * t + 29587) 1 ((589 * t + 202) * (253270 * t + 86271)) ((253270 * t + 86271) * (50654 * t + 17372)) 86
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_253270_113361 (n : Nat) (hn : 2 ≤ n) (h : n % 253270 = 113361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 253270 * t + 113361 := ⟨n / 253270, by omega⟩
  exact key _ (50654 * t + 22790) 589 (860 * t + 385) 43 (2 * (253270 * t + 113361)) ((253270 * t + 113361) * (1178 * t + 530)) (25327 * t + 11395)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_253270_208821 (n : Nat) (hn : 2 ≤ n) (h : n % 253270 = 208821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 253270 * t + 208821 := ⟨n / 253270, by omega⟩
  exact key _ (50654 * t + 41882) 589 (18490 * t + 15245) 2 (43 * (253270 * t + 208821)) ((253270 * t + 208821) * (25327 * t + 20941)) (1178 * t + 974)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_253270_249281 (n : Nat) (hn : 2 ≤ n) (h : n % 253270 = 249281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 253270 * t + 249281 := ⟨n / 253270, by omega⟩
  exact keyI _ (3216129 * t + 3165475) 50654 (1 * t + 1) 1 3216129 (by omega) (by omega) (by omega)

theorem mod_253330_55861 (n : Nat) (hn : 2 ≤ n) (h : n % 253330 = 55861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 253330 * t + 55861 := ⟨n / 253330, by omega⟩
  exact key _ (50666 * t + 11280) 539 (22090 * t + 4871) 2 (47 * (253330 * t + 55861)) ((253330 * t + 55861) * (25333 * t + 5640)) (1078 * t + 240)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_253330_240101 (n : Nat) (hn : 2 ≤ n) (h : n % 253330 = 240101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 253330 * t + 240101 := ⟨n / 253330, by omega⟩
  exact key _ (50666 * t + 48128) 539 (940 * t + 891) (2 * (253330 * t + 240101)) 47 (25333 * t + 24064) ((253330 * t + 240101) * (1078 * t + 1024))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_257070_105571 (n : Nat) (hn : 2 ≤ n) (h : n % 257070 = 105571) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 257070 * t + 105571 := ⟨n / 257070, by omega⟩
  exact key _ (51414 * t + 21156) 209 (1 * t + 1) 123 (209 * t + 86) ((257070 * t + 105571) * (418 * t + 172)) (246 * (257070 * t + 105571))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_257070_128941 (n : Nat) (hn : 2 ≤ n) (h : n % 257070 = 128941) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 257070 * t + 128941 := ⟨n / 257070, by omega⟩
  exact key _ (51414 * t + 25830) 209 (257070 * t * t + 258091 * t + 64779) 6 ((209 * t + 105) * (257070 * t + 128941)) ((257070 * t + 128941) * (8569 * t + 4305)) 246
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_257070_156001 (n : Nat) (hn : 2 ≤ n) (h : n % 257070 = 156001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 257070 * t + 156001 := ⟨n / 257070, by omega⟩
  exact key _ (51414 * t + 31242) 209 (1 * t + 1) 82 (209 * t + 127) ((257070 * t + 156001) * (627 * t + 381)) (246 * (257070 * t + 156001))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_257070_222421 (n : Nat) (hn : 2 ≤ n) (h : n % 257070 = 222421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 257070 * t + 222421 := ⟨n / 257070, by omega⟩
  exact key _ (51414 * t + 44526) 209 (257070 * t * t + 445051 * t + 192623) 6 ((209 * t + 181) * (257070 * t + 222421)) ((257070 * t + 222421) * (8569 * t + 7421)) 246
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_257070_249481 (n : Nat) (hn : 2 ≤ n) (h : n % 257070 = 249481) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 257070 * t + 249481 := ⟨n / 257070, by omega⟩
  exact key _ (51414 * t + 49938) 209 (1 * t + 1) 6 (209 * t + 203) ((257070 * t + 249481) * (8569 * t + 8323)) (246 * (257070 * t + 249481))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_258970_175961 (n : Nat) (hn : 2 ≤ n) (h : n % 258970 = 175961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 258970 * t + 175961 := ⟨n / 258970, by omega⟩
  exact keyI _ (1719 * t + 1168) 551 (1 * t + 1) 94 1719 (by omega) (by omega) (by omega)

theorem mod_258970_257251 (n : Nat) (hn : 2 ≤ n) (h : n % 258970 = 257251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 258970 * t + 257251 := ⟨n / 258970, by omega⟩
  exact keyI _ (83009 * t + 82458) 551 (1 * t + 1) 94 83009 (by omega) (by omega) (by omega)

theorem mod_260145_46351 (n : Nat) (hn : 2 ≤ n) (h : n % 260145 = 46351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 260145 * t + 46351 := ⟨n / 260145, by omega⟩
  exact keyI _ (449 * t + 80) 369 (1 * t + 1) 141 449 (by omega) (by omega) (by omega)

theorem mod_260145_121321 (n : Nat) (hn : 2 ≤ n) (h : n % 260145 = 121321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 260145 * t + 121321 := ⟨n / 260145, by omega⟩
  exact key _ (52029 * t + 24518) 1269 (260145 * t * t + 243911 * t + 57171) 41 ((1269 * t + 598) * (260145 * t + 121321)) ((260145 * t + 121321) * (1269 * t + 598)) 41
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_260145_250471 (n : Nat) (hn : 2 ≤ n) (h : n % 260145 = 250471) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 260145 * t + 250471 := ⟨n / 260145, by omega⟩
  exact key _ (52029 * t + 50348) 1269 (1 * t + 1) 41 (1269 * t + 1228) ((260145 * t + 250471) * (1269 * t + 1228)) (41 * (260145 * t + 250471))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_260145_259696 (n : Nat) (hn : 2 ≤ n) (h : n % 260145 = 259696) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 260145 * t + 259696 := ⟨n / 260145, by omega⟩
  exact keyI _ (213794 * t + 213425) 369 (1 * t + 1) 141 213794 (by omega) (by omega) (by omega)

theorem mod_260850_73951 (n : Nat) (hn : 2 ≤ n) (h : n % 260850 = 73951) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 260850 * t + 73951 := ⟨n / 260850, by omega⟩
  exact key _ (52170 * t + 14805) 74 (260850 * t * t + 147976 * t + 20988) 141 ((74 * t + 21) * (260850 * t + 73951)) ((260850 * t + 73951) * (370 * t + 105)) 705
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_263810_258871 (n : Nat) (hn : 2 ≤ n) (h : n % 263810 = 258871) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 263810 * t + 258871 := ⟨n / 263810, by omega⟩
  exact key _ (52762 * t + 52233) 2294 (1 * t + 1) 23 (2294 * t + 2271) ((263810 * t + 258871) * (2294 * t + 2271)) (23 * (263810 * t + 258871))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_263810_261401 (n : Nat) (hn : 2 ≤ n) (h : n % 263810 = 261401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 263810 * t + 261401 := ⟨n / 263810, by omega⟩
  exact key _ (52762 * t + 52739) 2294 (1 * t + 1) 1 (2294 * t + 2293) ((263810 * t + 261401) * (52762 * t + 52739)) (23 * (263810 * t + 261401))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_265050_210151 (n : Nat) (hn : 2 ≤ n) (h : n % 265050 = 210151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 265050 * t + 210151 := ⟨n / 265050, by omega⟩
  exact keyI _ (449 * t + 356) 93 (1 * t + 1) 570 449 (by omega) (by omega) (by omega)

theorem mod_265050_264601 (n : Nat) (hn : 2 ≤ n) (h : n % 265050 = 264601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 265050 * t + 264601 := ⟨n / 265050, by omega⟩
  exact keyI _ (54899 * t + 54806) 93 (1 * t + 1) 570 54899 (by omega) (by omega) (by omega)

theorem mod_267030_258751 (n : Nat) (hn : 2 ≤ n) (h : n % 267030 = 258751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 267030 * t + 258751 := ⟨n / 267030, by omega⟩
  exact key _ (53406 * t + 51948) 989 (1 * t + 1) 27 (989 * t + 962) ((267030 * t + 258751) * (1978 * t + 1924)) (54 * (267030 * t + 258751))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_270655_260226 (n : Nat) (hn : 2 ≤ n) (h : n % 270655 = 260226) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 270655 * t + 260226 := ⟨n / 270655, by omega⟩
  exact keyI _ (5424 * t + 5215) 209 (1 * t + 1) 259 5424 (by omega) (by omega) (by omega)

theorem mod_270655_265231 (n : Nat) (hn : 2 ≤ n) (h : n % 270655 = 265231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 270655 * t + 265231 := ⟨n / 270655, by omega⟩
  exact keyI _ (10429 * t + 10220) 209 (1 * t + 1) 259 10429 (by omega) (by omega) (by omega)

theorem mod_276830_238451 (n : Nat) (hn : 2 ≤ n) (h : n % 276830 = 238451) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 276830 * t + 238451 := ⟨n / 276830, by omega⟩
  exact key _ (55366 * t + 47709) 94 (276830 * t * t + 476996 * t + 205480) 589 ((94 * t + 81) * (276830 * t + 238451)) ((276830 * t + 238451) * (94 * t + 81)) 589
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_281015_245386 (n : Nat) (hn : 2 ≤ n) (h : n % 281015 = 245386) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 281015 * t + 245386 := ⟨n / 281015, by omega⟩
  exact keyI _ (1609 * t + 1405) 1813 (1 * t + 2) 31 1609 (by omega) (by omega) (by omega)

theorem mod_281015_279406 (n : Nat) (hn : 2 ≤ n) (h : n % 281015 = 279406) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 281015 * t + 279406 := ⟨n / 281015, by omega⟩
  exact keyI _ (316644 * t + 314831) 1813 (1 * t + 1) 31 316644 (by omega) (by omega) (by omega)

theorem mod_283679_283391 (n : Nat) (hn : 2 ≤ n) (h : n % 283679 = 283391) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 283679 * t + 283391 := ⟨n / 283679, by omega⟩
  exact keyII _ (1 * t + 1) 288 1 197 (1 * t + 289) (by omega) (by omega) (by omega)

theorem mod_285975_35281 (n : Nat) (hn : 2 ≤ n) (h : n % 285975 = 35281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 285975 * t + 35281 := ⟨n / 285975, by omega⟩
  exact key _ (57195 * t + 7130) 369 (24025 * t + 2964) 5 (31 * (285975 * t + 35281)) ((285975 * t + 35281) * (11439 * t + 1426)) (1845 * t + 230)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_285975_237556 (n : Nat) (hn : 2 ≤ n) (h : n % 285975 = 237556) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 285975 * t + 237556 := ⟨n / 285975, by omega⟩
  exact key _ (57195 * t + 47585) 369 (3875 * t + 3219) 31 (5 * (285975 * t + 237556)) ((285975 * t + 237556) * (1845 * t + 1535)) (11439 * t + 9517)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_286230_110041 (n : Nat) (hn : 2 ≤ n) (h : n % 286230 = 110041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 286230 * t + 110041 := ⟨n / 286230, by omega⟩
  exact key _ (57246 * t + 22043) 174 (286230 * t * t + 220256 * t + 42374) 329 ((174 * t + 67) * (286230 * t + 110041)) ((286230 * t + 110041) * (174 * t + 67)) 329
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_289050_285121 (n : Nat) (hn : 2 ≤ n) (h : n % 289050 = 285121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 289050 * t + 285121 := ⟨n / 289050, by omega⟩
  exact key _ (57810 * t + 57795) 3854 (1 * t + 1) 1 (3854 * t + 3853) ((289050 * t + 285121) * (57810 * t + 57795)) (15 * (289050 * t + 285121))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_291305_107591 (n : Nat) (hn : 2 ≤ n) (h : n % 291305 = 107591) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 291305 * t + 107591 := ⟨n / 291305, by omega⟩
  exact key _ (58261 * t + 21756) 1189 (291305 * t * t + 216371 * t + 40177) 49 ((1189 * t + 444) * (291305 * t + 107591)) ((291305 * t + 107591) * (1189 * t + 444)) 49
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_291305_278111 (n : Nat) (hn : 2 ≤ n) (h : n % 291305 = 278111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 291305 * t + 278111 := ⟨n / 291305, by omega⟩
  exact key _ (58261 * t + 55860) 1189 (1 * t + 1) 49 (1189 * t + 1140) ((291305 * t + 278111) * (1189 * t + 1140)) (49 * (291305 * t + 278111))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_291400_191001 (n : Nat) (hn : 2 ≤ n) (h : n % 291400 = 191001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 291400 * t + 191001 := ⟨n / 291400, by omega⟩
  exact keyI _ (3599 * t + 2359) 1240 (1 * t + 1) 47 3599 (by omega) (by omega) (by omega)

theorem mod_291400_287801 (n : Nat) (hn : 2 ≤ n) (h : n % 291400 = 287801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 291400 * t + 287801 := ⟨n / 291400, by omega⟩
  exact keyI _ (100399 * t + 99159) 1240 (1 * t + 1) 47 100399 (by omega) (by omega) (by omega)

theorem mod_292904_25433 (n : Nat) (hn : 2 ≤ n) (h : n % 292904 = 25433) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 292904 * t + 25433 := ⟨n / 292904, by omega⟩
  exact keyII _ (23 * t + 2) 849 23 3 (1 * t + 37) (by omega) (by omega) (by omega)

theorem mod_292904_284969 (n : Nat) (hn : 2 ≤ n) (h : n % 292904 = 284969) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 292904 * t + 284969 := ⟨n / 292904, by omega⟩
  exact keyII _ (849 * t + 826) 23 849 3 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_294690_22621 (n : Nat) (hn : 2 ≤ n) (h : n % 294690 = 22621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 294690 * t + 22621 := ⟨n / 294690, by omega⟩
  exact key _ (58938 * t + 4731) 1034 (16245 * t + 1247) 1 (57 * (294690 * t + 22621)) ((294690 * t + 22621) * (58938 * t + 4731)) (1034 * t + 83)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_294690_234661 (n : Nat) (hn : 2 ≤ n) (h : n % 294690 = 234661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 294690 * t + 234661 := ⟨n / 294690, by omega⟩
  exact key _ (58938 * t + 47139) 1034 (285 * t + 227) (1 * (294690 * t + 234661)) 57 (58938 * t + 47139) ((294690 * t + 234661) * (1034 * t + 827))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_297540_148321 (n : Nat) (hn : 2 ≤ n) (h : n % 297540 = 148321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 297540 * t + 148321 := ⟨n / 297540, by omega⟩
  exact key _ (59508 * t + 30105) 2204 (3645 * t + 1817) 1 (27 * (297540 * t + 148321)) ((297540 * t + 148321) * (59508 * t + 30105)) (2204 * t + 1115)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_297540_235801 (n : Nat) (hn : 2 ≤ n) (h : n % 297540 = 235801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 297540 * t + 235801 := ⟨n / 297540, by omega⟩
  exact key _ (59508 * t + 47601) 2204 (135 * t + 107) 27 (1 * (297540 * t + 235801)) ((297540 * t + 235801) * (2204 * t + 1763)) (59508 * t + 47601)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_298685_293436 (n : Nat) (hn : 2 ≤ n) (h : n % 298685 = 293436) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 298685 * t + 293436 := ⟨n / 298685, by omega⟩
  exact keyI _ (1764 * t + 1733) 31 (1 * t + 1) 1927 1764 (by omega) (by omega) (by omega)

theorem mod_298685_296921 (n : Nat) (hn : 2 ≤ n) (h : n % 298685 = 296921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 298685 * t + 296921 := ⟨n / 298685, by omega⟩
  exact keyI _ (5249 * t + 5218) 31 (1 * t + 1) 1927 5249 (by omega) (by omega) (by omega)

theorem mod_302290_107161 (n : Nat) (hn : 2 ≤ n) (h : n % 302290 = 107161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 302290 * t + 107161 := ⟨n / 302290, by omega⟩
  exact keyI _ (189 * t + 67) 1634 (1 * t + 9) 37 189 (by omega) (by omega) (by omega)

end FiveOverN
