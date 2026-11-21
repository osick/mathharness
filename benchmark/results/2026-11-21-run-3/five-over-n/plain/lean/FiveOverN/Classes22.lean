import FiveOverN.Key

namespace FiveOverN

theorem mod_36210790_7680611 (n : Nat) (hn : 2 ≤ n) (h : n % 36210790 = 7680611) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36210790 * t + 7680611 := ⟨n / 36210790, by omega⟩
  exact key _ (7242158 * t + 1539681) 17794 (36210790 * t * t + 15379016 * t + 1632896) 11 ((17794 * t + 3783) * (36210790 * t + 7680611)) ((36210790 * t + 7680611) * (658378 * t + 139971)) 407
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_36210790_27993981 (n : Nat) (hn : 2 ≤ n) (h : n % 36210790 = 27993981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36210790 * t + 27993981 := ⟨n / 36210790, by omega⟩
  exact key _ (7242158 * t + 5602355) 17794 (36210790 * t * t + 56005756 * t + 21655454) 11 ((17794 * t + 13765) * (36210790 * t + 27993981)) ((36210790 * t + 27993981) * (658378 * t + 509305)) 407
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_36323950_36314981 (n : Nat) (hn : 2 ≤ n) (h : n % 36323950 = 36314981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 36323950 * t + 36314981 := ⟨n / 36323950, by omega⟩
  exact key _ (7264790 * t + 7264790) 8969 (81) 10 726479 ((36323950 * t + 36314981) * (726479 * t + 726479)) ((36323950 * t + 36314981) * (10 * t + 10))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_37287450_22304251 (n : Nat) (hn : 2 ≤ n) (h : n % 37287450 = 22304251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 37287450 * t + 22304251 := ⟨n / 37287450, by omega⟩
  exact key _ (7457490 * t + 4461005) 774 (37287450 * t * t + 44609276 * t + 13342207) 5 ((774 * t + 463) * (37287450 * t + 22304251)) ((37287450 * t + 22304251) * (1491498 * t + 892201)) 9635
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_39118100_38602201 (n : Nat) (hn : 2 ≤ n) (h : n % 39118100 = 38602201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39118100 * t + 38602201 := ⟨n / 39118100, by omega⟩
  exact keyI _ (20456099 * t + 20186319) 269780 (1 * t + 1) 29 20456099 (by omega) (by omega) (by omega)

theorem mod_39214450_34346071 (n : Nat) (hn : 2 ≤ n) (h : n % 39214450 = 34346071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39214450 * t + 34346071 := ⟨n / 39214450, by omega⟩
  exact keyI _ 470 16687 3 (5719 * t + 5009) 5719 (by omega) (by omega) (by omega)

theorem mod_39623425_27831376 (n : Nat) (hn : 2 ≤ n) (h : n % 39623425 = 27831376) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39623425 * t + 27831376 := ⟨n / 39623425, by omega⟩
  exact keyI _ (5924 * t + 4161) 1763 (1 * t + 1) 4495 5924 (by omega) (by omega) (by omega)

theorem mod_39845850_14206501 (n : Nat) (hn : 2 ≤ n) (h : n % 39845850 = 14206501) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39845850 * t + 14206501 := ⟨n / 39845850, by omega⟩
  exact key _ (7969170 * t + 2842235) 4674 (39845850 * t * t + 28417676 * t + 5066803) 55 ((4674 * t + 1667) * (39845850 * t + 14206501)) ((39845850 * t + 14206501) * (144894 * t + 51677)) 1705
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_39845850_20037601 (n : Nat) (hn : 2 ≤ n) (h : n % 39845850 = 20037601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39845850 * t + 20037601 := ⟨n / 39845850, by omega⟩
  exact key _ (7969170 * t + 4008455) 4674 (39845850 * t * t + 40079876 * t + 10078819) 55 ((4674 * t + 2351) * (39845850 * t + 20037601)) ((39845850 * t + 20037601) * (144894 * t + 72881)) 1705
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_39845850_39372301 (n : Nat) (hn : 2 ≤ n) (h : n % 39845850 = 39372301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39845850 * t + 39372301 := ⟨n / 39845850, by omega⟩
  exact key _ (7969170 * t + 7875395) 4674 (1 * t + 1) 55 (4674 * t + 4619) ((39845850 * t + 39372301) * (144894 * t + 143189)) (1705 * (39845850 * t + 39372301))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_39881380_18506181 (n : Nat) (hn : 2 ≤ n) (h : n % 39881380 = 18506181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39881380 * t + 18506181 := ⟨n / 39881380, by omega⟩
  exact keyI _ 28 284867 5 (56979 * t + 26440) 56979 (by omega) (by omega) (by omega)

theorem mod_39972950_17265881 (n : Nat) (hn : 2 ≤ n) (h : n % 39972950 = 17265881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39972950 * t + 17265881 := ⟨n / 39972950, by omega⟩
  exact key _ (7994590 * t + 3453635) 2294 (87125 * t + 37633) 697 (5 * (39972950 * t + 17265881)) ((39972950 * t + 17265881) * (11470 * t + 4955)) (1598918 * t + 690727)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_39972950_31205881 (n : Nat) (hn : 2 ≤ n) (h : n % 39972950 = 31205881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39972950 * t + 31205881 := ⟨n / 39972950, by omega⟩
  exact key _ (7994590 * t + 6241635) 2294 (12145225 * t + 9481473) 5 (697 * (39972950 * t + 31205881)) ((39972950 * t + 31205881) * (1598918 * t + 1248327)) (11470 * t + 8955)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_39972950_39256231 (n : Nat) (hn : 2 ≤ n) (h : n % 39972950 = 39256231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39972950 * t + 39256231 := ⟨n / 39972950, by omega⟩
  exact key _ (7994590 * t + 7851705) 2294 (1 * t + 1) 41 (2294 * t + 2253) ((39972950 * t + 39256231) * (194990 * t + 191505)) (3485 * (39972950 * t + 39256231))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_39972950_39953231 (n : Nat) (hn : 2 ≤ n) (h : n % 39972950 = 39953231) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 39972950 * t + 39953231 := ⟨n / 39972950, by omega⟩
  exact key _ (7994590 * t + 7991105) 2294 (1 * t + 1) 1 (2294 * t + 2293) ((39972950 * t + 39953231) * (7994590 * t + 7991105)) (3485 * (39972950 * t + 39953231))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_40143510_29467351 (n : Nat) (hn : 2 ≤ n) (h : n % 40143510 = 29467351) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40143510 * t + 29467351 := ⟨n / 40143510, by omega⟩
  exact key _ (8028702 * t + 5893668) 989 (164754810 * t + 120938299) 2 (4059 * (40143510 * t + 29467351)) ((40143510 * t + 29467351) * (4014351 * t + 2946834)) (1978 * t + 1452)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_40208085_16235416 (n : Nat) (hn : 2 ≤ n) (h : n % 40208085 = 16235416) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40208085 * t + 16235416 := ⟨n / 40208085, by omega⟩
  exact key _ (8041617 * t + 3247157) 369 (1 * t + 2) 589 (369 * t + 149) ((40208085 * t + 16235416) * (13653 * t + 5513)) (21793 * (40208085 * t + 16235416))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_40443220_40438301 (n : Nat) (hn : 2 ≤ n) (h : n % 40443220 = 40438301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40443220 * t + 40438301 := ⟨n / 40443220, by omega⟩
  exact keyI _ (43838839 * t + 43833507) 5332 (1 * t + 1) 1517 43838839 (by omega) (by omega) (by omega)

theorem mod_40544900_9425001 (n : Nat) (hn : 2 ≤ n) (h : n % 40544900 = 9425001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40544900 * t + 9425001 := ⟨n / 40544900, by omega⟩
  exact key _ (8108980 * t + 1885180) 899 (1849100 * t + 429839) 220 (41 * (40544900 * t + 9425001)) ((40544900 * t + 9425001) * (36859 * t + 8569)) (197780 * t + 45980)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_40601890_29220801 (n : Nat) (hn : 2 ≤ n) (h : n % 40601890 = 29220801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40601890 * t + 29220801 := ⟨n / 40601890, by omega⟩
  exact keyI _ 41 198058 1 (198099 * t + 142570) 198099 (by omega) (by omega) (by omega)

theorem mod_40617675_32906476 (n : Nat) (hn : 2 ≤ n) (h : n % 40617675 = 32906476) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40617675 * t + 32906476 := ⟨n / 40617675, by omega⟩
  exact keyI _ (26774 * t + 21691) 31857 (1 * t + 2) 255 26774 (by omega) (by omega) (by omega)

theorem mod_40617675_40590901 (n : Nat) (hn : 2 ≤ n) (h : n % 40617675 = 40590901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 40617675 * t + 40590901 := ⟨n / 40617675, by omega⟩
  exact keyI _ (48328874 * t + 48297017) 31857 (1 * t + 1) 255 48328874 (by omega) (by omega) (by omega)

end FiveOverN
