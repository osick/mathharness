The statement is false. I found an explicit $n$ for which $n^{17}+9$ and $(n+1)^{17}+9$ share a divisor greater than 1, and I wrote this up in `result.md`.

**Counterexample**

- $n = 8424432925592889329288197322308900672459420460792433$
- $d = 8936582237915716659950962253358945635793453256935559$
- $\gcd\bigl(n^{17}+9,\ (n+1)^{17}+9\bigr) = d$

I re-ran the check from `result.md` and it printed `True True` and `True`. That exact integer computation is the proof.

**How I found it**

- The resultant of $f(x)=x^{17}+9$ and $f(x+1)$ is $R = d$. Every common divisor of $f(n)$ and $f(n+1)$ therefore divides $d$.
- Modulo $d$, the polynomial gcd of $f(x)$ and $f(x+1)$ is linear, and its root gives $n$.
- A brute-force search for $n \le 20000$ found nothing, so the counterexample is large.

**Caveats**

- $d$ passes a 13-base Miller–Rabin test but is not proven prime. That does not affect the counterexample.
- I did not look for the smallest counterexample.

I did not commit anything.