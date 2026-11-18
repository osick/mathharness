# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## No solutions of n!+1=m^2 for n up to 200000 other than 4, 5, 7 [brocard-search-small] - verified (re-run)

For every integer $n$ with $1 \le n \le 200000$, the number $n! + 1$ is the square of an integer if and only if
$n \in \{4, 5, 7\}$. (Indeed $4!+1 = 5^2$, $5!+1 = 11^2$, $7!+1 = 71^2$.)

**Proof.** The script `code/brocard_search.py` uses exact integer arithmetic throughout.

1. *Sieve.* Take primes $p > 200000$ (primality by the deterministic Miller–Rabin test with the first twelve
   prime bases, valid for all integers below $3.3 \cdot 10^{24}$). For $n \le 200000 < p$ we have
   $p \nmid n!$, and the script computes $n! \bmod p$ incrementally. If
   $(n!+1)^{(p-1)/2} \equiv -1 \pmod p$, then by Euler's criterion $n!+1$ is a quadratic non-residue modulo
   $p$, so it is not a perfect square, and $n$ is discarded. Primes are used one after another on the remaining
   $n$ until at most three remain.
2. *Exact check.* Every surviving $n$ is tested on the full integer $n!+1$ with `math.isqrt`; the script stops
   with an error if a survivor exceeds 3000 or is a non-square (that is, it never passes an undecided $n$).
3. The script asserts that the set of solutions is exactly $[4, 5, 7]$ and prints `OK`.

## n!+1 is a square iff n!/4 splits into two unitary divisors differing by 1 [brocard-unitary-split] - reviewed

Let $n \ge 4$ be an integer and put $N = n!/4$ (an integer, since $4 \mid 4! \mid n!$). For each prime $p$ let
$e_p = v_p(N)$ be the exponent of $p$ in $N$. The following are equivalent:

1. $n! + 1 = m^2$ for some integer $m$;
2. $N = a(a+1)$ for some positive integer $a$;
3. there is a set $S$ of primes $p \le n$ such that $D_S = \prod_{p \in S} p^{e_p}$ satisfies
   $\lvert D_S - N/D_S \rvert = 1$.

Moreover, when they hold, $m = \pm(2a+1)$, and $\{a, a+1\} = \{D_S, N/D_S\}$.

**Proof.** (1 ⇒ 2.) Suppose $n!+1 = m^2$. Replacing $m$ by $-m$ we may assume $m \ge 0$. Since $n \ge 2$, $n!$ is even, so
$m^2$ is odd and $m$ is odd; write $m = 2a+1$ with $a \ge 0$ an integer. Then
$n! = m^2 - 1 = (2a+1)^2 - 1 = 4a(a+1)$, so $N = n!/4 = a(a+1)$. Since $N \ge 24/4 = 6 > 0$, we have $a \ne 0$, so
$a$ is a positive integer.

(2 ⇒ 1.) If $N = a(a+1)$, then $(2a+1)^2 = 4a(a+1) + 1 = 4N + 1 = n! + 1$, so (1) holds with $m = 2a+1$.

(2 ⇒ 3.) Suppose $N = a(a+1)$ with $a \ge 1$. Any common divisor of $a$ and $a+1$ divides their difference $1$,
so $\gcd(a, a+1) = 1$. Every prime $p$ dividing $N$ divides $n!$, so $p \le n$. For such a prime, $p$ divides
$a(a+1)$ but not both factors; hence the whole power $p^{e_p}$ divides exactly one of $a$, $a+1$, and the other
factor is prime to $p$. Let $S$ be the set of primes $p \mid N$ with $p \mid a$. Then $a$ and $D_S$ have the same
exponent at every prime ($e_p$ for $p \in S$, and $0$ otherwise, because a prime dividing $a$ divides $N$ and so
lies in $S$), so $a = D_S$ and $N/D_S = a+1$. Thus $\lvert D_S - N/D_S \rvert = 1$.

(3 ⇒ 2.) Suppose $S$ is a set of primes $p \le n$ with $\lvert D_S - N/D_S\rvert = 1$. Since $D_S$ is a product of
prime powers $p^{e_p}$ each dividing $N$ and pairwise coprime, $D_S \mid N$, so $D_S$ and $N/D_S$ are positive
integers with product $N$ that differ by $1$. Let $a$ be the smaller of them; then the other is $a+1$, and
$N = a(a+1)$ with $a \ge 1$.

The "moreover" clause: in (1 ⇒ 2) $m = \pm(2a+1)$; in (2 ⇒ 3) $\{a, a+1\} = \{D_S, N/D_S\}$; and since $a(a+1) = N$
determines $a \ge 1$ uniquely ($a(a+1)$ is strictly increasing for $a \ge 1$), these are the same $a$.

## No solution with n > 200000 (Brocard's problem, open) [no-large-solution] - reviewed, rests on unchecked

There is no integer $n > 200000$ such that $n! + 1$ is the square of an integer.

**Proof.** Let $n > 200000$ and suppose $n! + 1 = m^2$ for an integer $m$. Since $n \ge 4$, [[brocard-unitary-split]]
(1 ⇒ 3) gives a set $S$ of primes $p \le n$ with $\lvert D_S - N/D_S \rvert = 1$, where $N = n!/4$,
$e_p = v_p(N)$ and $D_S = \prod_{p \in S} p^{e_p}$. This contradicts [[no-large-unitary-split]]. Hence no such $n$
exists.

## The solutions of n!+1 = m^2 [main] - reviewed, rests on unchecked

A positive integer $n$ has $n! + 1$ equal to the square of an integer if and only if $n \in \{4, 5, 7\}$.

**Proof.** Let $n$ be a positive integer. If $n \le 200000$, then by [[brocard-search-small]] $n!+1$ is a square if and only if
$n \in \{4,5,7\}$. If $n > 200000$, then $n!+1$ is not a square by [[no-large-solution]], and $n \notin \{4,5,7\}$.
So in both cases $n!+1$ is a square exactly when $n \in \{4,5,7\}$.

## Quadratic-residue obstruction from any prime above n [prime-shift-obstruction] - reviewed

Let $n \ge 1$ be an integer and suppose $n! + 1 = m^2$ for some integer $m$. Let $p > n$ be a prime, put
$k = p - n \ge 1$, and $c_k = (k-1)!\,\bigl((k-1)! + (-1)^k\bigr)$. Then $c_k$ is a square modulo $p$
(possibly $\equiv 0$); that is, the Legendre symbol satisfies $\left(\frac{c_k}{p}\right) \ne -1$ when $p$ is odd.
Moreover, if $p \mid c_k$, then $p^2 \mid n!+1$ in case $k = 1$ (Wilson prime), and in general
$p \mid (k-1)! + (-1)^k$ forces $p \mid m$.

Equivalently: $n!+1$ is not a perfect square whenever there is an odd prime $p > n$ with
$\left(\frac{c_{p-n}}{p}\right) = -1$.

**Proof.** Let $p > n$ be prime and $k = p - n$, so $1 \le k \le p$, and in fact $k \le p - 1$ because $n \ge 1$. All
congruences are modulo $p$. Since $k - 1 < p$, the factorial $f = (k-1)!$ is a product of integers in
$\{1, \dots, p-1\}$ (empty product $1$ if $k=1$), so $p \nmid f$ and $f$ is invertible modulo $p$.

Write $(p-1)! = n! \cdot \prod_{j=1}^{k-1} (p - j)$, which holds because $p - 1 = n + (k-1)$ and the factors
$n+1, \dots, p-1$ are exactly $p-(k-1), \dots, p-1$. Each $p - j \equiv -j$, so
$\prod_{j=1}^{k-1}(p-j) \equiv (-1)^{k-1} f$. Wilson's theorem gives $(p-1)! \equiv -1$, hence
$n! \,(-1)^{k-1} f \equiv -1$, i.e. $n! \equiv (-1)^k f^{-1}$ (multiply by $(-1)^{k-1}f^{-1}$ and use
$(-1)^{k-1}\cdot(-1) = (-1)^k$).

Therefore $m^2 = n! + 1 \equiv 1 + (-1)^k f^{-1} = f^{-1}\bigl(f + (-1)^k\bigr)$. Multiplying by $f^2$,
$(fm)^2 \equiv f\bigl(f + (-1)^k\bigr) = c_k$. So $c_k$ is congruent to a square modulo $p$; for odd $p$ this
means $\left(\frac{c_k}{p}\right) \in \{0, 1\}$, i.e. $\ne -1$.

For the "moreover" clause: if $p \mid c_k$ then, as $p \nmid f$, $p \mid f + (-1)^k$, so $(fm)^2 \equiv 0$, hence
$p \mid fm$ and, since $p \nmid f$, $p \mid m$. Then $p^2 \mid m^2 = n!+1$; for $k=1$ this says $p = n+1$ is a
Wilson prime. $\blacksquare$

## Wilson-type obstructions near a prime [wilson-obstructions] - reviewed

Let $n \ge 1$ be an integer and suppose $n! + 1 = m^2$ for some integer $m$. Then:

1. if $p = n+1$ is prime, then $p^2 \mid n! + 1$ (that is, $p$ is a Wilson prime);
2. if $p = n+2$ is prime and $p \ge 3$, then $p \equiv \pm 1 \pmod 8$;
3. if $p = n+3$ is prime and $p \ge 5$, then $p \equiv \pm 1 \pmod 8$.

Equivalently, $n!+1$ is not a perfect square whenever $n+1$ is a prime $p$ with $p^2 \nmid n!+1$, or $n+2$
or $n+3$ is a prime $p \equiv \pm 3 \pmod 8$.

**Proof.** Throughout, $p$ is an odd prime and all congruences are modulo $p$. We use Wilson's theorem,
$(p-1)! \equiv -1 \pmod p$, and the second supplement to quadratic reciprocity: for an odd prime $p$, the
residue $2$ is a nonzero square modulo $p$ if and only if $p \equiv \pm 1 \pmod 8$.

(1) Let $p = n+1$ be prime. By Wilson's theorem $p \mid n! + 1 = m^2$. Since $p$ is prime, $p \mid m$, hence
$p^2 \mid m^2 = n!+1$. (For $p = 2$, i.e. $n = 1$: $1!+1 = 2$ is not a square, so the implication holds
vacuously.)

(2) Let $p = n+2 \ge 3$ be prime. Then $(p-1)! = (p-2)!\,(p-1) \equiv -(p-2)!$, so Wilson gives
$-(p-2)! \equiv -1$, i.e. $n! = (p-2)! \equiv 1$. Hence $m^2 = n!+1 \equiv 2$. As $p$ is odd, $2 \not\equiv 0$,
so $2$ is a nonzero square modulo $p$, and therefore $p \equiv \pm 1 \pmod 8$.

(3) Let $p = n+3 \ge 5$ be prime. Then $(p-1)! = (p-3)!\,(p-2)(p-1) \equiv (p-3)!\,(-2)(-1) = 2\,(p-3)!$, so
Wilson gives $2\,(p-3)! \equiv -1$. Since $p$ is odd, $2$ is invertible; let $h$ denote the inverse of $2$
modulo $p$. Then $n! = (p-3)! \equiv -h$, so $m^2 = n!+1 \equiv 1 - h \equiv 2h - h = h$ (using $2h \equiv 1$).
Here $h \not\equiv 0$, so $h \equiv m^2$ is a nonzero square modulo $p$. Since $4h \equiv 2$ and $4 = 2^2$ is
a nonzero square, $2 \equiv 2^2 \cdot m^2 = (2m)^2$ is a nonzero square modulo $p$. Therefore $p \equiv \pm 1 \pmod 8$. $\blacksquare$

# What it does not present as proved

- For n > 200000, no unitary divisor of n!/4 is within 1 of its cofactor [no-large-unitary-split]: open
