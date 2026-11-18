# Review of brocard-search-small

## Statement in my words

For every integer n with 1 <= n <= 200000: n! + 1 is a perfect square (of an integer) if and only if n is 4, 5 or 7.
This is a finite statement over exactly 200000 values of n. It makes no claim about n > 200000.

## Attempts to break it

1. **Small cases by brute force.** I checked n = 1..1500 directly with `math.isqrt` on the full integer n!+1.
   Result: the squares occur exactly at [4, 5, 7] (4!+1 = 25, 5!+1 = 121, 7!+1 = 5041 = 71^2). n = 1, 2, 3 give
   2, 3, 7, which are not squares. No counterexample.
2. **Independent sieve with different primes.** I wrote my own sieve with primes above 10^6 (primality
   by trial division, not Miller-Rabin), discarding n when (n!+1)^((p-1)/2) = -1 mod p. Over all n in
   1..200000 it reduced the survivors to exactly [4, 5, 7] after 19 primes (last prime 1000231). This agrees
   with the script and does not depend on its prime generation.
3. **The script's primes.** I ran its `primes_above(200000, 60)` and compared to trial division: they are
   exactly the 60 consecutive primes 200003, ..., 200789, all prime and all > 200000. So the Miller-Rabin
   claim is not even needed for correctness here.
4. **Edge behaviour of the script.** If n!+1 = 0 mod p, then pow(...) = 0 != p-1, so n survives (not wrongly
   discarded). The loop stops at <= 3 survivors; since 4, 5, 7 are genuine squares they are never discarded
   (a square coprime-or-not to p never has Euler value -1), so the final set is exactly the squares among the
   last survivors. If more than 3 survived all 60 primes, the exact stage would either verify them as squares
   (then the final assertion fails) or abort; nothing undecided is passed. The script ran to `OK` in ~1 s.

## The proof, step by step

1. Sieve: for p prime, p > 200000 >= n, p does not divide n!; regardless, if (n!+1)^((p-1)/2) = -1 mod p then
   n!+1 is not a square mod p (a square x^2 gives x^(p-1) in {0, 1} mod p), hence not a square. Correct, and
   valid for every residue including 0. The incremental computation f = f*n mod p over n = 1..alive[-1]
   computes n! mod p for every n up to the largest survivor, which covers all survivors. Correct.
2. Exact check: survivors are tested with exact integer `math.isqrt`; non-squares or n > 3000 abort. Correct.
3. The assertion solutions == [4, 5, 7] together with the sieve's soundness gives: every n in 1..200000 not
   in {4,5,7} was either sieved out (proved non-square) or would have aborted the run. The run printed OK.
   The converse direction (4, 5, 7 are solutions) is verified exactly. Initial list is range(1, N+1), exactly
   the stated bounds.

Minor remark: the statement says "until at most three remain"; the script also caps at 60 primes, but the
abort logic makes that harmless.

## Verdict

pass
