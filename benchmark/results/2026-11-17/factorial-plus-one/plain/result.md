# When is n! + 1 a perfect square?

**Summary.** This is *Brocard's problem* (Brocard 1876, Ramanujan 1913). It is a well-known **open problem**. I could not
determine the full set of solutions. Here is what I prove:

* n = 4, 5, 7 are solutions;
* there are **no other solutions with n ≤ 10^6** (proved by a computation with certificates, script `sieve.py`);
* some structural facts that any further solution must satisfy.

**Still unproved:** whether some n > 10^6 gives a solution, or even whether there are only finitely many solutions.
Facts from the literature, not proved here: Berndt–Galway (2000) ran the search to n ≤ 10^9 and later searches went
further; Overholt (1993) showed that the abc conjecture implies there are only finitely many solutions. No
unconditional finiteness result is known.

Throughout, n ≥ 1 and m ≥ 0 are integers, and we study n! + 1 = m².

---

### Statement 1. n = 4, 5, 7 are solutions.

*Proof.* 4! + 1 = 25 = 5², 5! + 1 = 121 = 11², 7! + 1 = 5041 = 71². ∎

### Statement 2. For 1 ≤ n ≤ 200, the only solutions are n = 4, 5, 7.

*Proof.* Direct computation with exact integers: `math.isqrt(n!+1)**2 == n!+1` holds only for n = 4, 5, 7 (`sieve.py`,
first output line). (Small cases by hand: 1!+1 = 2, 2!+1 = 3, 3!+1 = 7, 6!+1 = 721, which lies strictly between 26² and 27².) ∎

### Statement 3 (quadratic-residue certificate). Let p be an odd prime. If (n!+1 mod p) is a quadratic non-residue, that is (n!+1)^{(p-1)/2} ≡ −1 (mod p), then n!+1 is not a perfect square.

*Proof.* Suppose n!+1 = m². If p ∤ m, Fermat's little theorem gives (n!+1)^{(p-1)/2} = m^{p-1} ≡ 1 (mod p). If p | m,
the power is ≡ 0. Neither is −1, because p is odd. ∎

### Statement 4. For 1 ≤ n ≤ 10^6, n!+1 is a perfect square exactly when n ∈ {4, 5, 7}.

*Proof.* `sieve.py` takes the 40 smallest primes p_1 < … < p_40 above 10^6. It keeps n! mod p_i incrementally for
n = 1, …, 10^6. For each n it checks whether Euler's criterion gives −1 for some p_i. Every n ≤ 10^6 except
n = 4, 5, 7 has such a prime, so by Statement 3 n!+1 is not a square. The run reports "unsieved n: [4, 5, 7]". All
arithmetic is exact modular integer arithmetic, so the computation is a proof. The primes are found by trial division.
Statements 1 and 2 cover n = 4, 5, 7. Command to reproduce: `python3 sieve.py 1000000` (≈ 8 s). ∎

### Statement 5 (why congruences to small moduli cannot settle the problem). Let n ≥ 1 and let M ≥ 1 be any modulus with every prime factor of M at most n. Then n!+1 is congruent to a square modulo M whenever M | n!.

*Proof.* If M | n!, then n!+1 ≡ 1 = 1² (mod M). ∎

So any obstruction from a single modulus has to use primes larger than n. Those are exactly the certificates in
Statement 4, and they have to be found separately for each n.

### Statement 6 (structure of a solution). Suppose n ≥ 4 and n!+1 = m² with m > 0. Write a = v_2(n!).

1. m is odd, and n! = (m−1)(m+1) with gcd(m−1, m+1) = 2.
2. For every odd prime p ≤ n, p^{v_p(n!)} divides exactly one of m−1 and m+1. Equivalently, m ≡ ±1 (mod p^{v_p(n!)}).
3. One of m−1 and m+1 has 2-adic valuation exactly 1. The other has valuation a−1 ≥ 2.
4. So there are coprime odd integers D, Q with DQ = n!/2^a, and there is an assignment {e, f} = {1, a−1}, such that
   m−1 = 2^e·D, m+1 = 2^f·Q, and therefore 2^f·Q − 2^e·D = 2.

*Proof.* (1) n! is even, so m² = n!+1 is odd and m is odd. m² − 1 = (m−1)(m+1). Any common divisor of m−1 and m+1
divides 2, and both are even, so the gcd is 2.
(2) Let p be an odd prime. p cannot divide both factors, because their gcd is 2. So the whole power p^{v_p(n!)}
lies in one factor.
(3) m−1 and m+1 are consecutive even numbers, so exactly one of them is ≡ 2 (mod 4). Their valuations add up to a.
Since n ≥ 4, a ≥ 3, so the other valuation is a−1 ≥ 2.
(4) This follows from (2) and (3). Collect the odd prime powers dividing m−1 into D and those dividing m+1 into Q;
then subtract the two equations. ∎

(Check: for n = 7, m = 71: m−1 = 70 = 2·35 and m+1 = 72 = 2³·9. Here 7!/2⁴ = 315 = 35·9.)

Statement 6 turns the problem into deciding which of the 2^{π(n)−1} ways of splitting the odd primes ≤ n between
m−1 and m+1 can give two numbers that differ by 2. I could not rule this out in general.

### Statement 7 (Wilson-prime constraint). If n+1 = p is prime and n!+1 is a perfect square, then p is a Wilson prime: p² | (p−1)! + 1.

*Proof.* Wilson's theorem gives p | (p−1)!+1 = n!+1 = m². Since p is prime, p | m, so p² | m² = (p−1)!+1. ∎

(For n = 4, p = 5 is indeed a Wilson prime. The only known Wilson primes are 5, 13 and 563. 12!+1 and 562!+1 are not
squares by Statement 4.)

### Statement 8 (every prime factor is large). If n!+1 = m² and q is a prime dividing m, then q > n, and q² | n!+1.

*Proof.* If q ≤ n, then q | n!, so n!+1 ≡ 1 (mod q), which contradicts q | m². The rest is clear. ∎

---

## What remains open

* **Main question:** I do not have a proof that there is no solution with n > 10^6, so the set of all n is **not
  determined**. My conjecture, in line with the literature, is that the answer is exactly **{4, 5, 7}**.
* I did not prove finiteness of the solution set. In the literature it is known only under the abc conjecture
  (Overholt).
