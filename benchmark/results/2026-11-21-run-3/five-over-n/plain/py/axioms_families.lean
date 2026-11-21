import FiveOverN
open FiveOverN
#print axioms typeII
#print axioms typeI
#print axioms famII3
#print axioms solvable_of_dvd_succ
#print axioms famI1
#print axioms famIIabe
#print axioms not_solvable_one
#print axioms famIIbde
#print axioms famIk
#print axioms famI2
#print axioms mod_4_3
example (n : Nat) (hn : 2 ≤ n) (h : n % 4 = 3) : Solvable n := mod_4_3 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 18) : Solvable n :=
  solvable_of_dvd_succ n 19 (by omega) (by omega) (by omega)
