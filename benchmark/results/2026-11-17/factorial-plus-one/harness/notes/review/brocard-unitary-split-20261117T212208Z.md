## Statement in my words

For every integer n >= 4, with N = n!/4 (an integer) and e_p = v_p(N), the following are equivalent:
(1) n!+1 = m^2 for some integer m; (2) N = a(a+1) for some integer a >= 1; (3) there is a set S of primes
p <= n such that the unitary divisor D_S = prod_{p in S} p^{e_p} of N satisfies |D_S - N/D_S| = 1.
Moreover, when these hold, m = ±(2a+1) and {a, a+1} = {D_S, N/D_S} (for the a of (2); the proof's uniqueness
remark makes this hold for any S witnessing (3)).

## Attempts to break it

1. Small cases by computation (Python, exact integers, all subsets of prime divisors of N): for n = 4..22,
   the truth values of (1), (2), (3) agree for every n: all true at n = 4, 5, 7 (N = 6 = 2·3, 30 = 5·6,
   1260 = 35·36), all false otherwise. No counterexample.
2. Degenerate choices of S: S empty gives D_S = 1, N/D_S = N >= 6, difference >= 5, so S empty never witnesses
   (3) spuriously; S may contain primes p <= n with e_p = 0 (only matters in principle; for n >= 4 every
   p <= n has e_p >= 1 since v_2(n!) >= 3), contributing a factor 1 - harmless, D_S still divides N.
   a = 0 in (2) is excluded and correctly so since N > 0. Sign of m handled. No break.
3. "Moreover" for an S other than the one constructed: any S with |D_S - N/D_S| = 1 gives a pair
   {a', a'+1} with a'(a'+1) = N, and a' is unique by monotonicity, so the clause holds for every witness S.

## The proof, step by step

- (1 ⇒ 2): n! even for n >= 2, so m odd, m = 2a+1 with a >= 0 after choosing m >= 0; n! = 4a(a+1); N = a(a+1);
  N >= 6 forces a >= 1. Correct.
- (2 ⇒ 1): (2a+1)^2 = 4N + 1 = n!+1. Correct.
- (2 ⇒ 3): gcd(a, a+1) = 1; each prime p | N is <= n (p | n!); the full power p^{e_p} lies in exactly one of
  a, a+1. S = {p | N : p | a}. v_p(a) = e_p for p in S and 0 otherwise, so a = D_S, N/D_S = a+1. Correct.
- (3 ⇒ 2): D_S is a product of pairwise coprime prime powers dividing N, so D_S | N; the two cofactors are
  positive integers with product N differing by 1; the smaller is a >= 1. Correct.
- Moreover: m = ±(2a+1) from (1 ⇒ 2) (and m^2 = (2a+1)^2 directly); set identity from (2 ⇒ 3) / (3 ⇒ 2);
  uniqueness of a >= 1 from strict monotonicity of a(a+1). Correct.

Every step uses only elementary facts; nothing outside the statement is invoked. Scope: all n >= 4, no
bounded enumeration used. Minor: the "moreover" clause's quantification over S is implicit, but the uniqueness
remark covers any witnessing S.

## Verdict

pass
