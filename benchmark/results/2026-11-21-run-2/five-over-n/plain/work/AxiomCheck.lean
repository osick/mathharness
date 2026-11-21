import FiveOverN
open FiveOverN
example : ∀ (n : Nat), 2 ≤ n → n % 4 = 3 → Solvable n := mod_4_3
#print axioms mod_4_3
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 2 → Solvable n := mod_5_2
#print axioms mod_5_2
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 3 → Solvable n := mod_5_3
#print axioms mod_5_3
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 4 → Solvable n := mod_5_4
#print axioms mod_5_4
example : ∀ (n : Nat), 2 ≤ n → n % 9 = 4 → Solvable n := mod_9_4
#print axioms mod_9_4
example : ∀ (n : Nat), 2 ≤ n → n % 9 = 7 → Solvable n := mod_9_7
#print axioms mod_9_7
example : ∀ (n : Nat), 2 ≤ n → n % 14 = 9 → Solvable n := mod_14_9
#print axioms mod_14_9
example : ∀ (n : Nat), 2 ≤ n → n % 14 = 11 → Solvable n := mod_14_11
#print axioms mod_14_11
example : ∀ (n : Nat), 2 ≤ n → n % 14 = 13 → Solvable n := mod_14_13
#print axioms mod_14_13
example : ∀ (n : Nat), 2 ≤ n → n % 15 = 11 → Solvable n := mod_15_11
#print axioms mod_15_11
example : ∀ (n : Nat), 2 ≤ n → n % 34 = 27 → Solvable n := mod_34_27
#print axioms mod_34_27
example : ∀ (n : Nat), 2 ≤ n → n % 34 = 29 → Solvable n := mod_34_29
#print axioms mod_34_29
example : ∀ (n : Nat), 2 ≤ n → n % 34 = 33 → Solvable n := mod_34_33
#print axioms mod_34_33
example : ∀ (n : Nat), 2 ≤ n → n % 35 = 26 → Solvable n := mod_35_26
#print axioms mod_35_26
example : ∀ (n : Nat), 2 ≤ n → n % 35 = 31 → Solvable n := mod_35_31
#print axioms mod_35_31
example : ∀ (n : Nat), 2 ≤ n → n % 39 = 19 → Solvable n := mod_39_19
#print axioms mod_39_19
example : ∀ (n : Nat), 2 ≤ n → n % 39 = 31 → Solvable n := mod_39_31
#print axioms mod_39_31
example : ∀ (n : Nat), 2 ≤ n → n % 39 = 34 → Solvable n := mod_39_34
#print axioms mod_39_34
example : ∀ (n : Nat), 2 ≤ n → n % 39 = 37 → Solvable n := mod_39_37
#print axioms mod_39_37
example : ∀ (n : Nat), 2 ≤ n → n % 65 = 36 → Solvable n := mod_65_36
#print axioms mod_65_36
example : ∀ (n : Nat), 2 ≤ n → n % 65 = 51 → Solvable n := mod_65_51
#print axioms mod_65_51
example : ∀ (n : Nat), 2 ≤ n → n % 65 = 56 → Solvable n := mod_65_56
#print axioms mod_65_56
example : ∀ (n : Nat), 2 ≤ n → n % 69 = 31 → Solvable n := mod_69_31
#print axioms mod_69_31
example : ∀ (n : Nat), 2 ≤ n → n % 69 = 34 → Solvable n := mod_69_34
#print axioms mod_69_34
example : ∀ (n : Nat), 2 ≤ n → n % 69 = 49 → Solvable n := mod_69_49
#print axioms mod_69_49
example : ∀ (n : Nat), 2 ≤ n → n % 69 = 55 → Solvable n := mod_69_55
#print axioms mod_69_55
example : ∀ (n : Nat), 2 ≤ n → n % 69 = 64 → Solvable n := mod_69_64
#print axioms mod_69_64
example : ∀ (n : Nat), 2 ≤ n → n % 69 = 67 → Solvable n := mod_69_67
#print axioms mod_69_67
example : ∀ (n : Nat), 2 ≤ n → n % 85 = 66 → Solvable n := mod_85_66
#print axioms mod_85_66
example : ∀ (n : Nat), 2 ≤ n → n % 85 = 76 → Solvable n := mod_85_76
#print axioms mod_85_76
example : ∀ (n : Nat), 2 ≤ n → n % 115 = 51 → Solvable n := mod_115_51
#print axioms mod_115_51
example : ∀ (n : Nat), 2 ≤ n → n % 115 = 61 → Solvable n := mod_115_61
#print axioms mod_115_61
example : ∀ (n : Nat), 2 ≤ n → n % 115 = 66 → Solvable n := mod_115_66
#print axioms mod_115_66
example : ∀ (n : Nat), 2 ≤ n → n % 115 = 86 → Solvable n := mod_115_86
#print axioms mod_115_86
example : ∀ (n : Nat), 2 ≤ n → n % 115 = 91 → Solvable n := mod_115_91
#print axioms mod_115_91
example : ∀ (n : Nat), 2 ≤ n → n % 115 = 106 → Solvable n := mod_115_106
#print axioms mod_115_106
example : ∀ (n : Nat), 2 ≤ n → n % 115 = 111 → Solvable n := mod_115_111
#print axioms mod_115_111
example : ∀ (n : Nat), 2 ≤ n → n % 119 = 99 → Solvable n := mod_119_99
#print axioms mod_119_99
example : ∀ (n : Nat), 2 ≤ n → n % 119 = 113 → Solvable n := mod_119_113
#print axioms mod_119_113
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 41 → Solvable n := mod_130_41
#print axioms mod_130_41
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 61 → Solvable n := mod_130_61
#print axioms mod_130_61
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 81 → Solvable n := mod_130_81
#print axioms mod_130_81
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 111 → Solvable n := mod_130_111
#print axioms mod_130_111
example : ∀ (n : Nat), 2 ≤ n → n % 170 = 111 → Solvable n := mod_170_111
#print axioms mod_170_111
example : ∀ (n : Nat), 2 ≤ n → n % 170 = 121 → Solvable n := mod_170_121
#print axioms mod_170_121
example : ∀ (n : Nat), 2 ≤ n → n % 255 = 91 → Solvable n := mod_255_91
#print axioms mod_255_91
example : ∀ (n : Nat), 2 ≤ n → n % 255 = 241 → Solvable n := mod_255_241
#print axioms mod_255_241
example : ∀ (n : Nat), 2 ≤ n → n % 299 = 196 → Solvable n := mod_299_196
#print axioms mod_299_196
example : ∀ (n : Nat), 2 ≤ n → n % 299 = 209 → Solvable n := mod_299_209
#print axioms mod_299_209
example : ∀ (n : Nat), 2 ≤ n → n % 510 = 211 → Solvable n := mod_510_211
#print axioms mod_510_211
example : ∀ (n : Nat), 2 ≤ n → n % 510 = 481 → Solvable n := mod_510_481
#print axioms mod_510_481
example : ∀ (n : Nat), 2 ≤ n → n % 690 = 361 → Solvable n := mod_690_361
#print axioms mod_690_361
example : ∀ (n : Nat), 2 ≤ n → n % 690 = 421 → Solvable n := mod_690_421
#print axioms mod_690_421
example : ∀ (n : Nat), 2 ≤ n → n % 690 = 631 → Solvable n := mod_690_631
#print axioms mod_690_631
example : ∀ (n : Nat), 2 ≤ n → n % 1190 = 421 → Solvable n := mod_1190_421
#print axioms mod_1190_421
example : ∀ (n : Nat), 2 ≤ n → n % 1190 = 701 → Solvable n := mod_1190_701
#print axioms mod_1190_701
example : ∀ (n : Nat), 2 ≤ n → n % 1449 = 1324 → Solvable n := mod_1449_1324
#print axioms mod_1449_1324
example : ∀ (n : Nat), 2 ≤ n → n % 25 = 11 → Solvable n := mod_25_11
#print axioms mod_25_11
example : ∀ (n : Nat), 2 ≤ n → n % 25 = 16 → Solvable n := mod_25_16
#print axioms mod_25_16
example : ∀ (n : Nat), 2 ≤ n → n % 3450 = 2881 → Solvable n := mod_3450_2881
#print axioms mod_3450_2881
example : ∀ (n : Nat), 2 ≤ n → n % 36225 = 20476 → Solvable n := mod_36225_20476
#print axioms mod_36225_20476
example : ∀ (n : Nat), 2 ≤ n → n % 12075 = 7456 → Solvable n := mod_12075_7456
#print axioms mod_12075_7456
example : ∀ (n : Nat), 2 ≤ n → n % 2 = 0 → Solvable n := mod_2_0
#print axioms mod_2_0
example : ∀ (n : Nat), 2 ≤ n → n % 3 = 0 → Solvable n := mod_3_0
#print axioms mod_3_0
example : ∀ (n : Nat), 2 ≤ n → n % 7 = 0 → Solvable n := mod_7_0
#print axioms mod_7_0
example : ∀ (n : Nat), 2 ≤ n → n % 13 = 0 → Solvable n := mod_13_0
#print axioms mod_13_0
example : ∀ (n : Nat), 2 ≤ n → n % 17 = 0 → Solvable n := mod_17_0
#print axioms mod_17_0
example : ∀ (n : Nat), 2 ≤ n → n % 23 = 0 → Solvable n := mod_23_0
#print axioms mod_23_0
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 0 → Solvable n := mod_5_0
#print axioms mod_5_0
