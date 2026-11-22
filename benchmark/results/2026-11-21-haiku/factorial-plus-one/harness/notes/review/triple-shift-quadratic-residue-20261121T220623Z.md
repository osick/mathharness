## Statement in my words

For every prime p >= 7, with n = p - 3: if n! + 1 equals m^2 for some integer m, then there is an integer x with x^2 = 2 (mod p). No other hypotheses; the proof stands alone (no imported results beyond Wilson's theorem).

## Attempts to break it

1. Small cases. p = 7 gives n = 4, and 4! + 1 = 25 = 5^2. Then 2 is a square mod 7 (3^2 = 9 = 2), so the conclusion holds. p = 11 gives n = 8, 8! + 1 = 40321, which is not a square (200^2 = 40000, 201^2 = 40401), so the hypothesis fails and nothing is claimed. No counterexample.
2. Algebra check independent of the written proof. Mod p, (p-1)! = (p-1)(p-2) n! and (p-1)(p-2) = (-1)(-2) = 2, so 2 n! = (p-1)! = -1 (mod p) by Wilson. Hence n! + 1 = 1/2 (mod p) and 4 (n!+1) = 2 (mod p). If m^2 = n!+1 then (2m)^2 = 2 (mod p). The conclusion follows. The argument does not depend on p >= 7 except to make n >= 0 well defined; the statement is true as written.
3. Degenerate inputs: p >= 7 excludes p = 2, 3, 5 where n = p - 3 would be negative or zero; the hypothesis is only needed for the factorial identity, which holds for n >= 0 anyway. No degenerate failure found.

## The proof, step by step

1. Wilson's theorem: (p-1)! = -1 (mod p) for prime p. Valid, standard.
2. (p-1)! = (p-1)(p-2)(p-3)! = (p-1)(p-2) n!. Valid since p-3 >= 4 >= 1, so the factorial splits as stated.
3. (p-1) = -1 and (p-2) = -2 (mod p), so (p-1)(p-2) = 2 (mod p). Valid.
4. Hence (p-1)! = 2 n! (mod p), and with step 1, 2 n! = -1 (mod p). Valid.
5. 2 is invertible mod p since p is odd, so n! = -2^{-1} (mod p) and n! + 1 = 2^{-1} (mod p). Valid.
6. Assume n! + 1 = m^2. Then m^2 = 2^{-1} (mod p). Multiply by 4: (2m)^2 = 4 * 2^{-1} = 2 (mod p). Valid, and x = 2m is an integer.

Every step uses only Wilson's theorem and elementary modular arithmetic. No external statement is needed, and the conclusion is proved for every prime p >= 7 as stated (not a special case or an enumeration).

## Verdict

pass. Every step is justified; the statement is proved as written for all primes p >= 7.
