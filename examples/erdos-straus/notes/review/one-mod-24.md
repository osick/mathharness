## Statement in my words
For every prime p with p ≡ 1 (mod 24), there exist positive integers x, y, z (not necessarily distinct) with 4/p = 1/x + 1/y + 1/z.

## Attempts to break it
- Smallest cases: the primes ≡ 1 mod 24 below 200 are 73, 97, 193 (25 and 49 are composite, so p ≥ 73 holds). 73 ≡ 3 mod 5 falls under mod-five-seven. 97 ≡ 97 mod 840 has 97 mod 7 = 6, so it also falls under mod-five-seven. 193 ≡ 3 mod 5 does as well. Nothing to refute.
- Case-coverage check by computation: I enumerated all r in [0, 840) with r ≡ 1 mod 24, r not divisible by 5 or 7, r mod 5 not in {2,3} and r mod 7 not in {3,5,6}. The result is exactly {1, 121, 169, 289, 361, 529}. No residue class escapes both dependencies.
- Degenerate cases: p = 5 or 7 would give residue 0 mod 5 or 7 and fall outside both case splits. Both are excluded because p ≡ 1 mod 24 forces p ≥ 73. p = 2 or 3 is impossible.

## The proof, step by step
1. p ≥ 73. True: 1, 25 and 49 are not prime. So p is not 5 or 7, and the residues mod 5 and mod 7 are nonzero. Correct.
2. Case p ≡ 2, 3 mod 5 or p ≡ 3, 5, 6 mod 7. mod-five-seven applies exactly as stated, since its hypothesis n ≡ 1 mod 24 holds. Correct.
3. Otherwise p mod 5 ∈ {1, 4} and p mod 7 ∈ {1, 2, 4}. CRT modulo 840 = 24·5·7 (pairwise coprime) gives 1·2·3 = 6 classes. I checked the listed residues by hand. Mod 24 they are 0, 5, 7, 12, 15, 22 times 24, plus 1. Their (mod 5, mod 7) pairs are (1,1), (1,2), (4,1), (4,2), (1,4), (4,4), which are distinct and admissible. They are therefore exactly the six classes, and the script confirms this. Correct.
4. mordell-classes applies to primes in those six classes, and p is prime. Correct use, within the dependency's hypotheses.

Remark: the dependency mordell-classes is itself an open conjecture, so this lemma is only as strong as that dependency. mh tracks that status, so it does not count against this proof. The lemma is a bookkeeping reduction: all of its mathematical content lies in mordell-classes and mod-five-seven.

## Verdict
pass. Every step is justified given the stated dependencies. The case split is exhaustive, which I verified by hand and by enumeration mod 840.
