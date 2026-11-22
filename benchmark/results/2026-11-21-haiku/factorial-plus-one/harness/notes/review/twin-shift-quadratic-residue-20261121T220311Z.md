## Statement in my words

For every odd prime p >= 5, with n = p-2: if n!+1 is the square of an integer, then there exists an integer x with x^2 ≡ 2 (mod p). Quantifiers: p ranges over primes, the hypothesis is "n!+1 = m^2 for some integer m", the conclusion is "2 is a quadratic residue mod p". Nothing else is claimed. The statement is a conditional, so it is vacuous for every p where n!+1 is not a square. The statement is well-formed.

## Attempts to break it

1. Small cases. p=5: n=3, 3!=6 ≡ 1 (mod 5), so n!+1 ≡ 2; 2 is a QR mod 5 (4^2=16≡1, 3^2=9≡4 ... and indeed 2 is a non-residue mod 5, but 3!+1=7 is not a square, so the hypothesis fails and the implication holds vacuously). p=7: n=5, 5!=120 ≡ 1 (mod 7), so n!+1 ≡ 2; here 2 ≡ 3^2 = 9 (mod 7) is a QR, consistent. p=11: n=9, 9! ≡ 1 (mod 11) by Wilson applied to 10! ≡ -1 with 10 ≡ -1. Each check agrees with the claimed congruence n! ≡ 1 (mod p). No counterexample.
2. Algebraic attack on the implication itself: if the hypothesis holds, then m^2 = n!+1 ≡ 2 (mod p), so 2 is a square mod p. Could the hypothesis hold while 2 is a non-residue? Only if the congruence n!+1 ≡ 2 failed, which the proof rules out. Degenerate cases: p=5 is the smallest allowed prime, n=3 is positive, so no empty or zero issue. Nothing breaks.

## The proof, step by step

1. Wilson's theorem: (p-1)! ≡ -1 (mod p). Valid for prime p. Uses only primality.
2. (p-1)! = (p-1)·(p-2)! = (p-1)·n!. Valid since n = p-2 >= 3 so (p-2)! = n!; identity is direct from the definition of factorial.
3. p-1 ≡ -1 (mod p), so (p-1)! ≡ -n! (mod p). Valid.
4. Combining steps 1 and 3: -1 ≡ -n! (mod p), so n! ≡ 1 (mod p), hence n!+1 ≡ 2 (mod p). Valid (cancellation of -1 is legitimate in Z/pZ).
5. If n!+1 = m^2 for an integer m, then m^2 ≡ 2 (mod p), so x := m witnesses the conclusion. Valid.

The proof uses only Wilson's theorem and elementary congruence arithmetic, which are standard. No step is unjustified. Scope check: the proof proves the statement as written, for all primes p >= 5; it is not a bounded search and it does not claim more.

## Verdict

pass. I tried to refute the statement with small cases and by direct analysis of the implication, and found no counterexample. Each step of the proof is justified. Note that the statement is a modest observation: it does not determine the set of n with n!+1 a square, but it is stated as a proposition and proves what it says.
