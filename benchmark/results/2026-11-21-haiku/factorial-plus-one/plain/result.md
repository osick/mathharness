# Result: when is n! + 1 a perfect square?

**Status.** The problem is not solved. I can prove that n = 4, 5, 7 work and that n = 1, 2, 3, 6 do not. I can verify by exact computation that there are no further solutions up to n = 5000, but that is not a proof for all n. The full determination is Brocard's problem (Brocard 1876, Ramanujan 1913), which is open.

## Proved statements

**1.** The integers n = 4, 5, 7 satisfy n! + 1 = m^2 for some integer m.

*Proof.* 4! + 1 = 25 = 5^2, 5! + 1 = 121 = 11^2, 7! + 1 = 5041 = 71^2. ∎

**2.** The integers n = 1, 2, 3, 6 do not satisfy n! + 1 = m^2.

*Proof.* 1! + 1 = 2, 2! + 1 = 3, 3! + 1 = 7 are not squares, since 1 < 2 < 4, 1 < 3 < 4, and 4 < 7 < 9. 6! + 1 = 721 satisfies 26^2 = 676 < 721 < 729 = 27^2, so it is not a square. ∎

**3.** Reduction. If n! + 1 = m^2 with m a positive integer, then n! = (m − 1)(m + 1). Since m^2 − 1 is even for odd m, and n! is even for n ≥ 2, m is odd for n ≥ 2. So the problem is equivalent to finding all n with n! = (m−1)(m+1) for some integer m.

*Proof.* Immediate from the definitions. ∎

**4.** (Computational, not a proof.) For 1 ≤ n ≤ 5000, the only n with n! + 1 a perfect square are n = 4, 5, 7.

*Verification.* I computed n! exactly with Python integers for each n ≤ 5000 and tested whether isqrt(n! + 1)^2 = n! + 1. The hits were (4, 5), (5, 11), (7, 71). This is a finite check and says nothing about n > 5000.

## What remains open

- **Open:** For all n > 7, whether n! + 1 is a perfect square. No unconditional proof is known to me, and I did not find one in the time spent. The statement "the set of solutions is exactly {4, 5, 7}" is equivalent to Brocard's problem, which is an open problem in number theory.
- **Known conditional result (cited, not reproved here):** Overholt (1993) showed that the abc conjecture would imply that there are only finitely many solutions. Under that conjecture a finite computer search would then settle the problem. I did not verify this argument.
- **Known computational result (cited, not reproved here):** Berndt and Galway (2000) reported that there are no further solutions for n < 10^9. I have only checked n ≤ 5000 myself.

## Conclusion

The set of solutions contains {4, 5, 7}, and the verified data suggests equality, but the set is not determined with a complete proof. Settling it needs either a proof that n! + 1 is never a square for large n, which is an open problem, or a conditional argument such as the abc route above.
