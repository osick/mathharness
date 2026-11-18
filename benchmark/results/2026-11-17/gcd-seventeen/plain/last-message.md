The statement is **false**. Here is a counterexample:

- n = 8424432925592889329288197322308900672459420460792433
- gcd(n¹⁷+9, (n+1)¹⁷+9) = p = 8936582237915716659950962253358945635793453256935559

Anybody can check this with plain Python: `math.gcd(n**17+9, (n+1)**17+9)` returns p. That check alone answers the question, because it shows a common divisor greater than 1.

`result.md` also proves these, with complete proofs:

1. **Resultant:** the resultant of x¹⁷+9 and (x+1)¹⁷+9 is exactly p. I got this by computing the 34×34 determinant over the integers with no rounding or modular shortcuts.
2. **p is prime:** proved with a chain of Pocklington certificates. Each step has an explicit witness and was checked by the script. The probabilistic primality test in the scripts is only used to help factor numbers. The proof itself does not depend on it.
3. **All counterexamples:** for every n, the gcd is either 1 or p. It is p exactly when n ≡ r (mod p), where r is the n above. This follows because the gcd always divides the resultant, and the polynomial gcd of the two expressions mod p is x − r. So the n above is the **smallest** counterexample, and the two numbers are coprime for every n below it.

Nothing about the question is left open. The proofs of 1–3 rest on exact computations in `res.py`, `root.py` and `cert.py`, which are in the folder.