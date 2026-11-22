---
kind: lemma
title: Square test for n!+1 as a pronic condition
---
For every positive integer $n$: $n!+1$ is the square of an integer if and only if $n! = 4a(a+1)$ for some integer $a$.

## Proof
Fix a positive integer $n$. Write $P(n)$ for "$n!+1$ is the square of an integer" and $Q(n)$ for "$n! = 4a(a+1)$ for some integer $a$".

*Case $n = 1$.* $1!+1 = 2$ is not a square, so $P(1)$ is false. Also $a(a+1)$ is a product of two consecutive integers, hence even, so $4a(a+1)$ is divisible by $8$; but $1! = 1$ is not divisible by $8$, so $Q(1)$ is false. Thus $P(1) \Leftrightarrow Q(1)$.

*Case $n \ge 2$.* Then $n!$ is even, so $n!+1$ is odd.

($P(n) \Rightarrow Q(n)$.) Suppose $n!+1 = m^2$ for an integer $m$. Replacing $m$ by $|m|$ we may assume $m \ge 0$. Since $m^2 = n!+1$ is odd, $m$ is odd, so $m = 2a+1$ for an integer $a$ (with $a \ge 0$). Then
$$n! = m^2 - 1 = (2a+1)^2 - 1 = 4a^2 + 4a = 4a(a+1),$$
which is $Q(n)$.

($Q(n) \Rightarrow P(n)$.) Suppose $n! = 4a(a+1)$ for an integer $a$. Then
$$n!+1 = 4a^2 + 4a + 1 = (2a+1)^2,$$
so $n!+1$ is the square of the integer $2a+1$.

Hence $P(n) \Leftrightarrow Q(n)$ for every positive integer $n$. $\blacksquare$

## Notes
Only algebra; no claim about which $n$ satisfy either side. Its use: the search for solutions of the goal is a search
for integers $a$ with $4a(a+1) = n!$, i.e. for $n!/4$ written as a product of two consecutive integers.
