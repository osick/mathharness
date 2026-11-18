## Statement in my words

For the specific integer n = 8424432925592889329288197322308900672459420460792433 (so n >= 1), the integer
p = 8936582237915716659950962253358945635793453256935559 > 1 divides both n^17+9 and (n+1)^17+9, and
gcd(n^17+9, (n+1)^17+9) equals p exactly. Hence the answer to the problem ("for every n >= 1 the two numbers
are coprime?") is no.

## Attempts to break it

1. Independent modular check, not using the big powers: computed pow(n,17,p)+9 mod p and pow(n+1,17,p)+9 mod p
   with Python's three-argument pow. Both are 0. Outcome: divisibility confirmed independently of the script.
2. Full exact recomputation: a = n**17+9, b = (n+1)**17+9 as Python ints (exact, arbitrary precision),
   a % p == 0, b % p == 0, math.gcd(a,b) == p. All true. Outcome: the stronger claim gcd = p also holds.
3. Sanity on the problem: small n in 1..2999 give gcd 1 throughout, consistent with the counterexample being
   huge (no contradiction with the claim; just confirms nothing simpler was missed in a way that matters).
   Also checked p > 1 trivially, n >= 1, p odd, and 2^(p-1) = 1 mod p (Fermat probable prime; not needed).
4. Re-ran `python3 code/check_n.py` as given: prints gcd = p and passes all asserts.

## The proof, step by step

- The proof is a direct exact computation. Python ints are exact, so a and b are computed exactly; `%` and
  `math.gcd` are exact. The asserts check a % p == 0, b % p == 0, d > 1, d == p. They passed on my re-run.
- The constants n and p in the script match the statement digit for digit (checked by copying the same
  literals into my independent check, which agreed).
- Scope: the statement is about one n; the computation covers exactly that n. A single witness suffices to
  answer the question "no". Primality of p is not needed and is not claimed.

## Verdict

pass
