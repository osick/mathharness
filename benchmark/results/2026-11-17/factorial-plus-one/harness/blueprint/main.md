---
kind: theorem
title: "The solutions of n!+1 = m^2"
uses: [brocard-search-small, no-large-solution]
---

A positive integer $n$ has $n! + 1$ equal to the square of an integer if and only if $n \in \{4, 5, 7\}$.

## Proof
Let $n$ be a positive integer. If $n \le 200000$, then by [[brocard-search-small]] $n!+1$ is a square if and only if
$n \in \{4,5,7\}$. If $n > 200000$, then $n!+1$ is not a square by [[no-large-solution]], and $n \notin \{4,5,7\}$.
So in both cases $n!+1$ is a square exactly when $n \in \{4,5,7\}$.

## Notes
The proof is a split at $200000$; all the difficulty is in [[no-large-solution]], which is Brocard's problem and
open. So this goal stands or falls with an open conjecture. Realistic targets on the way: raise the computational
bound (cite the published searches), enter the conditional result (abc implies finitely many solutions, Overholt
1993) as a cited statement, and prove unconditional restrictions on a hypothetical large solution
(e.g. $m$ odd, $m \equiv \pm 1 \pmod{p}$ structure, $(m-1)(m+1) = n!$ with $\gcd(m-1,m+1)=2$).
