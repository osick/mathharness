---
kind: proposition
title: Brocard at n = p-2 forces 2 to be a square mod p
---
Let $p$ be an odd prime with $p \ge 5$ and put $n = p-2$. If $n!+1$ is the square of an integer, then there is an integer $x$ with $x^2 \equiv 2 \pmod p$.

## Proof
Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$. Also $(p-1)! = (p-1)\cdot(p-2)! = (p-1)\cdot n!$, and $p-1 \equiv -1 \pmod p$, so $(p-1)! \equiv -\,n! \pmod p$. Hence $n! \equiv 1 \pmod p$, and therefore
$$n!+1 \equiv 2 \pmod p.$$

Suppose $n!+1 = m^2$ for some integer $m$. Then $m^2 \equiv 2 \pmod p$, so $x := m$ is the required integer. $\blacksquare$

## Notes
This is a congruence obstruction whose modulus $p = n+2$ grows with $n$, so it is not the fixed-modulus obstruction recorded as a dead end. It is a filter only: it does not bound $n$, and it says nothing when $n+2$ is composite. By the second supplementary law of quadratic reciprocity (not used above, and not checked against a source here), $2$ is a square mod an odd prime $p$ exactly when $p \equiv \pm 1 \pmod 8$, so the conclusion is equivalent to $p \equiv \pm 1 \pmod 8$. The hypothesis $p \ge 5$ excludes $p = 3$, where $n = 1$ and $1!+1 = 2$ is not a square. Among the known solutions $n = 4, 5, 7$, only $n = 5$ has $n+2$ prime ($p = 7$), and there $7 \equiv -1 \pmod 8$, consistent with the conclusion.
