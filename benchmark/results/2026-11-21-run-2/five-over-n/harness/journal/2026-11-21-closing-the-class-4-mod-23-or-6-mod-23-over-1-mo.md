---
kind: dead-end
title: "Closing the class 4 mod 23 or 6 mod 23 (over 1 mod 278460) completely by case distinctions modulo further primes, which would give a scored theorem with modulus 6404580 and no growth of L"
at: "2026-11-21T10:56:11Z"
why: "Tree search to depth 2 with the primes 19, 11, 29, 31, 37, 41, 43, 47, 53 (code/explore_tree.py --tree, unchecked): no class closes. The best split always leaves 2 or 3 subclasses (4 mod 23: 19 leaves 1, 2; then 11 leaves 2 and 3. 6 mod 23: 19 leaves 1, 10, 11; then 11 leaves 3, 2, 2), and the subclass that is 1 modulo the new prime is left in all cases but one. The open set shrinks by a factor of 3 to 9 per prime but the number of open classes doubles or triples."
reopen_if: "a prime or prime power is found that closes a class (larger primes, prime powers and depth 3 were not tried), or an identity outside the seven families"
---
