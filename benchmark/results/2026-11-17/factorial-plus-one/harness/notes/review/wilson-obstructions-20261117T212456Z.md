## Statement in my words

For every integer n >= 1 with n! + 1 = m^2 (m an integer):
1. if p = n+1 is prime, then p^2 divides n!+1;
2. if p = n+2 is prime (automatically p >= 3), then p ≡ ±1 (mod 8);
3. if p = n+3 is prime and p >= 5 (automatic since n >= 1), then p ≡ ±1 (mod 8).
The "equivalently" sentence is the contrapositive of these three implications.

## Attempts to break it

- Known solutions n = 4, 5, 7: n=4: n+1=5 prime and 25 | 25; n+3=7 ≡ 7 (mod 8). n=5: n+2=7 ≡ 7 (mod 8); n+1=6, n+3=8 not prime. n=7: n+1=8, n+2=9, n+3=10 not prime. All consistent.
- Degenerate cases: n=1 gives p=n+1=2 (1!+1=2 not a square: vacuous), p=n+2=3, p=n+3=4 not prime. Part 3 never meets p=3 since n>=1. No hypothesis is missing.
- Computation for n = 1..2999: for every prime p = n+2 or n+3, the Legendre symbol of (n!+1) mod p equals 1 exactly when p ≡ ±1 (mod 8) (0 mismatches), confirming the congruences n! ≡ 1 resp. n! ≡ -1/2 that drive parts 2, 3; and p | n!+1 for every prime p = n+1. No counterexample.

## The proof, step by step

- (1) Wilson: p | (p-1)!+1 = m^2; p prime so p | m, so p^2 | m^2. p=2 handled separately (vacuous; also Wilson holds for p=2). Correct.
- (2) (p-1)! = (p-2)!(p-1) ≡ -(p-2)!, Wilson gives (p-2)! ≡ 1, so m^2 ≡ 2, nonzero mod odd p, so 2 is a QR, hence p ≡ ±1 (mod 8) by the second supplement. Correct.
- (3) (p-1)! ≡ (p-3)!(-2)(-1) = 2(p-3)!, so 2(p-3)! ≡ -1, (p-3)! ≡ -h with h = 2^{-1}; m^2 ≡ 1-h = h (since 2h ≡ 1), nonzero. Then 2 ≡ 4h ≡ (2m)^2, nonzero QR, so p ≡ ±1 (mod 8). Correct. (Note p >= 5 ensures p-1, p-2 are distinct from the factors of (p-3)!, though the identity holds for p=3 too.)
- Uses only Wilson's theorem and the second supplement of quadratic reciprocity, both standard and correctly stated.
- Scope: proves the statement for all n >= 1 as written.

## Verdict

pass
