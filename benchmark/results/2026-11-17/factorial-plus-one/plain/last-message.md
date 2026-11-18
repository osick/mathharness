I could not determine the full set of n, because this is Brocard's problem, which is still open. What I proved is that n! + 1 is a perfect square for n = 4, 5, 7 and for no other n up to 10^6. Everything is written up in `result.md` as numbered statements with full proofs.

**What is proved:**
- **Solutions:** 4!+1 = 5², 5!+1 = 11², 7!+1 = 71².
- **No others for n ≤ 200:** checked directly with exact integer arithmetic.
- **No others for n ≤ 10^6:** checked by computer. For each n, the script `sieve.py` finds a prime p above 10^6 for which n!+1 is a quadratic non-residue mod p. That rules out a square, so each case is settled by an exact check, not by sampling. All n up to 10^6 except 4, 5, 7 were ruled out; the run takes about 8 seconds (`python3 sieve.py 1000000`).
- **Why small moduli can't help:** n!+1 leaves remainder 1 modulo any divisor of n!, so every congruence obstruction must use primes larger than n.
- **Structure of any solution:** n! = (m−1)(m+1), where the two factors share only the factor 2. So each odd prime power in n! lies entirely in one factor, and the powers of 2 split as 2¹ in one factor and the rest in the other. The problem becomes: can the primes up to n be split between two numbers that differ by exactly 2?
- **If n+1 is prime:** a solution forces n+1 to be a Wilson prime, a prime p with p² dividing (p−1)!+1.
- **If m² = n!+1:** every prime factor of m is larger than n.

**What remains open (stated in `result.md`):**
- There is no proof that no solution exists for n > 10^6, and no proof that there are only finitely many solutions. My conjecture is that the answer is exactly {4, 5, 7}.
- Two results from the literature are cited but not reproduced: the computer search reaching n ≤ 10^9 (Berndt–Galway), and finiteness assuming the abc conjecture (Overholt).