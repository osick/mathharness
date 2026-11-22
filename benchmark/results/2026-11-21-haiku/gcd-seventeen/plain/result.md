# Result

## Answer

The statement is **false**. There is an integer $n \ge 1$ for which $n^{17}+9$ and $(n+1)^{17}+9$ have a common divisor greater than $1$.

## 1. Counterexample

**Statement.** Let

$$
n = 8424432925592889329288197322308900672459420460792433,
$$

$$
d = 8936582237915716659950962253358945635793453256935559 .
$$

Then $n \ge 1$, $d > 1$, and $d$ divides both $n^{17}+9$ and $(n+1)^{17}+9$. In fact

$$
\gcd\bigl(n^{17}+9,\ (n+1)^{17}+9\bigr) = d .
$$

**Check (anybody can repeat).** Python 3, exact integer arithmetic:

```python
from math import gcd
n = 8424432925592889329288197322308900672459420460792433
d = 8936582237915716659950962253358945635793453256935559
a = n**17 + 9
b = (n + 1)**17 + 9
print(a % d == 0, b % d == 0)   # True True
print(gcd(a, b) == d)           # True
```

The output of this check was `True True` and `True` when run here.

**Proof.** The check above is a complete proof: it exhibits $n \ge 1$ and $d>1$ with $d \mid n^{17}+9$ and $d \mid (n+1)^{17}+9$, and these divisibilities are verified by exact integer computation. No approximation or probabilistic step is involved in the verification.

## 2. How the counterexample was found (not needed for the proof)

1. Let $f(x)=x^{17}+9$. Then $R := \operatorname{Res}_x\bigl(f(x), f(x+1)\bigr)$ is an integer, and by the resultant identity $A(x)f(x)+B(x)f(x+1)=R$ with $A,B\in\mathbb{Z}[x]$. Hence for every integer $n$, $\gcd(f(n), f(n+1)) \mid R$. Computing the Sylvester determinant exactly gave
   $$R = 8936582237915716659950962253358945635793453256935559 .$$
   So $d=R$ is the only possible common prime-type obstruction, and a common divisor $>1$ for some $n$ must come from a prime (or prime power) dividing $R$.
2. Trial division of $R$ by all primes below $10^6$ found no factor. A Miller–Rabin test with 13 bases reported $R$ as a probable prime. This was **not** needed for the counterexample.
3. Working modulo $R$, the polynomial gcd of $f(x)$ and $f(x+1)$ in $(\mathbb{Z}/R\mathbb{Z})[x]$ is linear, $x - n_0$ up to a unit. Its root gives $n = n_0 \bmod R$, which was then checked exactly as in Section 1.
4. A brute-force search of $n\le 20000$ found no common divisor $>1$, which is consistent with the counterexample being large.

## 3. Remaining open points

- Nothing is left open for the question as stated: the answer is **no**, and Section 1 proves it.
- The primality of $R$ is only probable (Miller–Rabin), and it does not affect the counterexample.
- I did not search for the smallest counterexample. The smallest $n$ with a common factor $>1$ may be much smaller than the one given here, but it is not required by the problem.
