---
kind: proposition
title: "No solution with n > 200000 (Brocard's problem, open)"
uses: [brocard-unitary-split, no-large-unitary-split]
---

There is no integer $n > 200000$ such that $n! + 1$ is the square of an integer.

## Proof
Let $n > 200000$ and suppose $n! + 1 = m^2$ for an integer $m$. Since $n \ge 4$, [[brocard-unitary-split]]
(1 ⇒ 3) gives a set $S$ of primes $p \le n$ with $\lvert D_S - N/D_S \rvert = 1$, where $N = n!/4$,
$e_p = v_p(N)$ and $D_S = \prod_{p \in S} p^{e_p}$. This contradicts [[no-large-unitary-split]]. Hence no such $n$
exists.

## Notes
This is Brocard's problem (H. Brocard, 1876; S. Ramanujan, 1913), open; the proof above only moves the difficulty
into [[no-large-unitary-split]], which is the crux of the route. Known partial
results to bring in as cited statements: Overholt (1993) showed that a weak form of the abc conjecture implies there
are only finitely many solutions; Dabrowski (1996) and others give conditional and density results; computational
searches exclude all $n$ up to at least $10^9$ (Berndt and Galway, 2000).
