# Referee report: wilson-prime-reduction

## Statement in my words

Let p be a prime and n = p-1. If (p-1)!+1 is the square of some integer m, then p^2 divides (p-1)!+1. Equivalently, p is a Wilson prime (p^2 | (p-1)!+1). The statement is a conditional: the hypothesis "(p-1)!+1 is a perfect square" is only used to conclude p^2 | N. No hypothesis is needed beyond p prime. The case p = 2 is included and is vacuous because 2 is not a square.

## Attempts to break it

- Small cases. p=2: N=2, not a square, hypothesis fails, statement vacuous. p=3: N=3, not a square, vacuous. p=5: N=25=5^2, hypothesis holds, and 25 is divisible by 25, so the conclusion holds (5 is a known Wilson prime). p=7: N=721=7*103, not a square, vacuous. No counterexample.
- Structural attempt: the conclusion would fail only if p | N but p^2 does not divide N and N is a square. If N = m^2 and p | N then p | m because p is prime, so p^2 | m^2 = N. No gap in this chain. A counterexample would need a prime p dividing a square without its square dividing it, which is impossible for prime p.
- Wilson's theorem input: (p-1)! = -1 mod p is the standard Wilson theorem, valid for every prime p, so p | N always holds.

No attempt produced a counterexample.

## The proof, step by step

1. Wilson's theorem: for prime p, (p-1)! ≡ -1 (mod p). Hence p | (p-1)!+1 = N. Justified by the standard theorem (cited as known, holds for all primes including p=2).
2. Assume N = m^2 for an integer m. Then p | m^2.
3. Since p is prime and p | m·m, Euclid's lemma gives p | m.
4. Write m = p k. Then m^2 = p^2 k^2, so p^2 | m^2 = N. This is the claim.
5. The p = 2 remark: N = 2 is not a square, so the hypothesis is never met; this is consistent with the general argument, which does not need a separate case.

Every step is justified by Wilson's theorem or Euclid's lemma. The statement is proved as written, for all primes p, not a special case. The statement's "That is" identifies the conclusion with the definition of a Wilson prime, which is the standard definition (p^2 | (p-1)!+1), so that identification is correct.

## Verdict

pass: I tried to break it and could not. Wilson's theorem and Euclid's lemma justify every step; the proof covers all primes p, including p = 2, and the conclusion p^2 | (p-1)!+1 is exactly the Wilson-prime condition.
