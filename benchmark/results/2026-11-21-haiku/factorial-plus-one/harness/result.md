# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## Under the ABC conjecture, only finitely many n have n!+1 a square [brocard-finite-under-abc] - reviewed

Assume the ABC conjecture. Then the set
$$N = \{\, n \in \mathbb{Z}_{\ge 1} : n!+1 \text{ is the square of an integer} \,\}$$
is finite.

**Proof.** Let $n \in N$, and let $x$ be an integer with $n!+1 = x^2$. Replacing $x$ by $|x|$ we may assume $x \ge 0$; since $n!+1 \ge 2$, we have $x \ge 2$, so $x$ is a positive integer. Then $x^2 - 1 = n!$, so $(x, n)$ is a solution in positive integers of $x^2 - 1 = n!$.

Define $\varphi : N \to \{\text{solutions}\}$ by $\varphi(n) = (x, n)$, where $x$ is the unique non-negative integer with $x^2 = n!+1$ (unique because $t \mapsto t^2$ is injective on non-negative integers). The map $\varphi$ is injective, since its second coordinate is $n$.

By [[abc-finiteness-luca]], under the ABC conjecture the set of solutions of $x^2 - 1 = n!$ in positive integers is finite. Hence its subset $\varphi(N)$ is finite, and so $N$, being in bijection with $\varphi(N)$, is finite. $\blacksquare$

## Exact check of n!+1 for 1 <= n <= 2000 [small-cases-computation] - verified (re-run)

For every integer $n$ with $1 \le n \le 2000$, the number $n!+1$ is the square of an integer if and only if $n \in \{4, 5, 7\}$.

**Proof.** (none)

## The set {4, 5, 7} follows from the computation up to 2000 and the tail beyond 2000 [main-reduction] - reviewed, rests on unchecked

Let $N = \{\, n \in \mathbb{Z}_{\ge 1} : n!+1 \text{ is the square of an integer} \,\}$. Then $N = \{4, 5, 7\}$,
provided that no integer $n \ge 2001$ lies in $N$.

**Proof.** Assume that no integer $n \ge 2001$ lies in $N$. We show $N = \{4, 5, 7\}$ by splitting $\mathbb{Z}_{\ge 1}$ into two
parts.

Let $n$ be a positive integer with $n \le 2000$. By [[small-cases-computation]], $n!+1$ is a perfect square if and
only if $n \in \{4, 5, 7\}$. So $N \cap \{1, \dots, 2000\} = \{4, 5, 7\}$.

Let $n \ge 2001$. By the assumption, $n \notin N$.

Hence $N = \{4, 5, 7\} \cup (N \cap \{n \ge 2001\}) = \{4, 5, 7\}$. $\blacksquare$

## Square test for n!+1 as a pronic condition [square-test-reformulation] - reviewed

For every positive integer $n$: $n!+1$ is the square of an integer if and only if $n! = 4a(a+1)$ for some integer $a$.

**Proof.** Fix a positive integer $n$. Write $P(n)$ for "$n!+1$ is the square of an integer" and $Q(n)$ for "$n! = 4a(a+1)$ for some integer $a$".

*Case $n = 1$.* $1!+1 = 2$ is not a square, so $P(1)$ is false. Also $a(a+1)$ is a product of two consecutive integers, hence even, so $4a(a+1)$ is divisible by $8$; but $1! = 1$ is not divisible by $8$, so $Q(1)$ is false. Thus $P(1) \Leftrightarrow Q(1)$.

*Case $n \ge 2$.* Then $n!$ is even, so $n!+1$ is odd.

($P(n) \Rightarrow Q(n)$.) Suppose $n!+1 = m^2$ for an integer $m$. Replacing $m$ by $|m|$ we may assume $m \ge 0$. Since $m^2 = n!+1$ is odd, $m$ is odd, so $m = 2a+1$ for an integer $a$ (with $a \ge 0$). Then
$$n! = m^2 - 1 = (2a+1)^2 - 1 = 4a^2 + 4a = 4a(a+1),$$
which is $Q(n)$.

($Q(n) \Rightarrow P(n)$.) Suppose $n! = 4a(a+1)$ for an integer $a$. Then
$$n!+1 = 4a^2 + 4a + 1 = (2a+1)^2,$$
so $n!+1$ is the square of the integer $2a+1$.

Hence $P(n) \Leftrightarrow Q(n)$ for every positive integer $n$. $\blacksquare$

## Odd prime powers of n! lie wholly in one of two consecutive factors [odd-prime-splitting] - reviewed

Let $n$ be a positive integer and let $a$ be a positive integer with $n! = 4a(a+1)$. Then for every odd prime $p$, the prime power $p^{v_p(n!)}$ divides $a$ or divides $a+1$.

**Proof.** Let $p$ be an odd prime and put $v = v_p(n!)$. Since $n! = 4\,a(a+1)$ and $4$ is coprime to $p$, we have $v_p(a(a+1)) = v_p(n!) = v$.

The integers $a$ and $a+1$ are coprime, so $p$ divides at most one of them. Hence $v_p(a(a+1)) = v_p(a) + v_p(a+1)$ has at most one nonzero summand, and that summand equals $v$. Three cases. If $p \mid a$, then $v_p(a) = v$, so $p^{v} \mid a$. If $p \mid a+1$, then $v_p(a+1) = v$, so $p^{v} \mid a+1$. If $p$ divides neither, then $v = 0$ and $p^{0} = 1$ divides $a$. In every case the claim holds. $\blacksquare

## Brocard at n = p-4 forces 42 to be a square mod p [quadshift-four-residue] - reviewed

Let $p \ge 11$ be a prime and put $n = p-4$. If $n!+1$ is the square of an integer, then there is an integer $x$ with $x^2 \equiv 42 \pmod p$.

**Proof.** Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$. Write $(p-1)! = n!\,(n+1)(n+2)(n+3) = n!\,(p-3)(p-2)(p-1)$. Modulo $p$ we have $p-1 \equiv -1$, $p-2 \equiv -2$, $p-3 \equiv -3$, so $(p-3)(p-2)(p-1) \equiv -6 \pmod p$. Hence $(p-1)! \equiv -6\cdot n! \pmod p$, and combined with Wilson's theorem, $-6\cdot n! \equiv -1$, that is $6\cdot n! \equiv 1 \pmod p$. Since $p \ge 11$, $p$ does not divide $6$, so $6$ is invertible modulo $p$ and $n! \equiv 6^{-1} \pmod p$. Therefore
$$n!+1 \equiv 1 + 6^{-1} = 6^{-1}\cdot 7 \pmod p.$$

Suppose $n!+1 = m^2$ for some integer $m$. Then $m^2 \equiv 6^{-1}\cdot 7 \pmod p$. Multiplying by $36$ gives $(6m)^2 \equiv 36\cdot 6^{-1}\cdot 7 = 42 \pmod p$, so $x := 6m$ is the required integer. $\blacksquare$

## Exact check of n!+1 for 2001 <= n <= 5000 [tail-2001-5000-computation] - verified (re-run)

For every integer $n$ with $2001 \le n \le 5000$, the number $n!+1$ is not the square of an integer.

**Proof.** (none)

## Brocard at n = p-3 forces 2 to be a square mod p [triple-shift-quadratic-residue] - reviewed

Let $p$ be a prime with $p \ge 7$ and put $n = p-3$. If $n!+1$ is the square of an integer, then there is an integer $x$ with $x^2 \equiv 2 \pmod p$.

**Proof.** Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$. Also $(p-1)! = (p-1)(p-2)\cdot(p-3)! = (p-1)(p-2)\cdot n!$. Modulo $p$ we have $p-1 \equiv -1$ and $p-2 \equiv -2$, so $(p-1)(p-2) \equiv 2$, and therefore $(p-1)! \equiv 2\cdot n! \pmod p$. Combining with Wilson's theorem, $2\cdot n! \equiv -1 \pmod p$, so $n! \equiv -2^{-1} \pmod p$, where $2^{-1}$ denotes an inverse of $2$ modulo $p$ (which exists since $p$ is odd). Hence
$$n!+1 \equiv 1 - 2^{-1} = 2^{-1} \pmod p.$$

Suppose $n!+1 = m^2$ for some integer $m$. Then $m^2 \equiv 2^{-1} \pmod p$, and multiplying by $4$ gives $(2m)^2 \equiv 4\cdot 2^{-1} = 2 \pmod p$. So $x := 2m$ is the required integer. $\blacksquare$

## Brocard at n = p-2 forces 2 to be a square mod p [twin-shift-quadratic-residue] - reviewed

Let $p$ be an odd prime with $p \ge 5$ and put $n = p-2$. If $n!+1$ is the square of an integer, then there is an integer $x$ with $x^2 \equiv 2 \pmod p$.

**Proof.** Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$. Also $(p-1)! = (p-1)\cdot(p-2)! = (p-1)\cdot n!$, and $p-1 \equiv -1 \pmod p$, so $(p-1)! \equiv -\,n! \pmod p$. Hence $n! \equiv 1 \pmod p$, and therefore
$$n!+1 \equiv 2 \pmod p.$$

Suppose $n!+1 = m^2$ for some integer $m$. Then $m^2 \equiv 2 \pmod p$, so $x := m$ is the required integer. $\blacksquare$

## Brocard at n = p-1 forces a Wilson prime [wilson-prime-reduction] - reviewed

Let $p$ be a prime and put $n = p-1$. If $n!+1$ is the square of an integer, then $p^2$ divides $n!+1 = (p-1)!+1$. That is, $p$ is a Wilson prime.

**Proof.** By Wilson's theorem, $(p-1)! \equiv -1 \pmod p$, so $N := (p-1)!+1$ is divisible by $p$.

Suppose $N = m^2$ for some integer $m$. Then $p \mid m^2$. Since $p$ is prime, $p \mid m$, hence $p^2 \mid m^2 = N$. This is the claim.

(For $p = 2$ the hypothesis is never satisfied, since $1!+1 = 2$ is not a square, so the statement holds vacuously.) $\blacksquare$

## Square case n = p-1 forces a Wilson prime [wilson-subcase-p-minus-1] - reviewed

Let $p \ge 2001$ be a prime. If $(p-1)!+1$ is the square of an integer, then $p^2$ divides $(p-1)!+1$; that is, $p$ is a Wilson prime.

**Proof.** Suppose $(p-1)!+1 = m^2$ for some integer $m$. Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$, so $(p-1)!+1 \equiv 0 \pmod p$. Hence $p \mid m^2$. As $p$ is prime, $p \mid m$, so $p^2 \mid m^2 = (p-1)!+1$. $\blacksquare$

# What it does not present as proved

- Conditional finiteness of solutions of x^2 - 1 = n! under the ABC conjecture [abc-finiteness-luca]: cited
- No n >= 2001 has n!+1 a perfect square [tail-beyond-2000]: open
- Brocard's problem - the only n with n!+1 a perfect square are n = 4, 5, 7 [main]: open
