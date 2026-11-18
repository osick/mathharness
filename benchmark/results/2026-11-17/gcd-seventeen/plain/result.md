# Result: the statement is FALSE

Let $f(x)=x^{17}+9$, $g(x)=(x+1)^{17}+9$, and

- $p = 8936582237915716659950962253358945635793453256935559$ (52 digits),
- $r = 8424432925592889329288197322308900672459420460792433$ (52 digits, $0<r<p$).

## Statement 1 (counterexample)
For $n=r$, $\gcd(n^{17}+9,\,(n+1)^{17}+9) = p > 1$.

*Check anybody can repeat* (plain Python, no libraries):
```python
from math import gcd
n = 8424432925592889329288197322308900672459420460792433
print(gcd(n**17 + 9, (n + 1)**17 + 9))
# -> 8936582237915716659950962253358945635793453256935559
```
Equivalently `pow(n,17,p) == p-9 and pow(n+1,17,p) == p-9`, both `True`.
This alone settles the question: the common divisor is $p>1$ (whether or not $p$ is prime).

## Statement 2
$\operatorname{Res}(f,g) = p$ (the Sylvester resultant, a $34\times34$ integer determinant).

*Proof (computation).* `res.py` builds the Sylvester matrix and evaluates its determinant exactly with
fraction-free Bareiss elimination over $\mathbb Z$; the output is exactly $p$.

## Statement 3
$p$ is prime.

*Proof.* Pocklington's criterion: if $n-1=FR$ with $F>\sqrt n$, and for every prime $q\mid F$ there is an
$a$ with $a^{n-1}\equiv1\pmod n$ and $\gcd(a^{(n-1)/q}-1,n)=1$, then $n$ is prime.
We have $p-1 = 2\cdot3^4\cdot17^4\cdot23\cdot29\cdot3167\cdot q_1$ with
$q_1=312670464570994265952961881644586656311 > \sqrt p$; $a=2$ works for $q_1$. Recursively
(`cert.py`, all checks asserted): $q_1$ is prime via $q_2=3204101478796137549954943\mid q_1-1$,
$q_2$ via $q_3=534016913132689591659157$, $q_3$ via $q_4=2066685616409$, and $q_4$ via
$43271\cdot3079 \mid q_4-1$ (these two by trial division); witness $a=2$ at every step and each
used factored part $F$ satisfies $F^2>n$.

## Statement 4 (complete description of the bad $n$)
For an integer $n$, $d_n:=\gcd(f(n),g(n))$ is either $1$ or $p$, and $d_n=p$ iff $n\equiv r\pmod p$.
In particular $n=r$ is the **smallest** positive integer for which the two numbers are not coprime;
for all $1\le n<r$ they are coprime.

*Proof.* Since $f$ is monic, there are $u,v\in\mathbb Z[x]$ with $uf+vg=\operatorname{Res}(f,g)=p$
(standard property of the resultant; the cofactors are integral as the Sylvester adjugate is
integral). Evaluating at $n$ gives $d_n\mid p$, so $d_n\in\{1,p\}$ by Statement 3.
Now $d_n=p$ iff $\bar n=n \bmod p$ is a common root of $\bar f,\bar g\in\mathbb F_p[x]$, i.e. a root of
$\gcd(\bar f,\bar g)$. The Euclidean algorithm in $\mathbb F_p[x]$ (`root.py`) gives
$\gcd(\bar f,\bar g)=x+512149312322827330662764931050044963334032796143126 = x-r$.
Hence $d_n=p \iff n\equiv r\pmod p$. As $0<r<p$, the least positive such $n$ is $r$. ∎

## What remains open
Nothing for the question as posed: it is answered negatively (Statement 1), and Statement 4 even
identifies all counterexamples. Statements 2–4 rely on exact integer computations in the included
scripts (`res.py`, `root.py`, `cert.py`), not on probabilistic tests; Miller–Rabin in `root.py` is only
used to steer the factorisation, the primality proof is the Pocklington chain.
