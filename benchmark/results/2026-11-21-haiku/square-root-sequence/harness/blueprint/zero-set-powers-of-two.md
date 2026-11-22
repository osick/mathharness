---
kind: lemma
title: The indices r with zero offset are exactly the powers of 2
uses: [entry-offset, offset-recursion]
---
Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$, let
$x_r = \min\{a_k : a_k \ge r^2\} - r^2$ for $r \ge 1$ (as in [[entry-offset]]), and let
$Z = \{ r \ge 1 : x_r = 0 \}$. Then $Z = \{2^n : n \ge 0\}$.

## Proof
*Claim A.* If $r \in Z$, then $2r \in Z$, and no integer $s$ with $r < s < 2r$ lies in $Z$.

Let $r \in Z$. We show by induction on $i$, for $0 \le i \le r-1$, that $x_{r+1+i} = r-1-i$.
For $i = 0$: $x_r = 0$ and [[offset-recursion]] (2) give $x_{r+1} = r-1$.
If $0 \le i \le r-2$ and $x_{r+1+i} = r-1-i$, then $x_{r+1+i} = r-1-i \ge 1$, so [[offset-recursion]] (1) gives
$x_{r+2+i} = r-2-i$, which completes the induction.

Taking $i = r-1$ gives $x_{2r} = 0$, so $2r \in Z$. For $0 \le i \le r-2$ we have $x_{r+1+i} = r-1-i \ge 1$, so
$r+1+i \notin Z$; these values $r+1+i$ are exactly the integers $s$ with $r < s < 2r$. This proves Claim A.

*Claim B.* $1 \in Z$. Indeed $e_1 = 1$ (the least term of the sequence is $a_1 = 1$), so $x_1 = 0$.

*Conclusion.* By Claim B and Claim A, induction gives $2^n \in Z$ for every $n \ge 0$. Conversely, let $z \in Z$ and
choose $n \ge 0$ with $2^n \le z < 2^{n+1}$. Since $2^n \in Z$, if $z > 2^n$ then $2^n < z < 2^{n+1} = 2\cdot 2^n$
would contradict Claim A. Hence $z = 2^n$. Therefore $Z = \{2^n : n \ge 0\}$. $\blacksquare$

## Notes
Claim A says the successor of each element of $Z$ is its double, so the zeros of the offsets form a doubling chain
starting at $1$. The first few zeros are $1, 2, 4, 8, 16, \dots$, matching the squares $1, 4, 16, 64, 256$ found
by `code/explore_squares.py`.
