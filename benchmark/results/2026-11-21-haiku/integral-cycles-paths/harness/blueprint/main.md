---
kind: theorem
title: Integral cycles and paths
uses: [path-not-integral, path-small-integral, cycle-small-integral, cycle-not-integral]
---
(a) For an integer $n \ge 1$, the path $P_n$ is integral if and only if $n \in \{1, 2\}$.
(b) For an integer $n \ge 3$, the cycle $C_n$ is integral if and only if $n \in \{3, 4, 6\}$.

## Proof
(a) If $n \in \{1,2\}$, then $P_n$ is integral by [[path-small-integral]]. If $n \ge 3$, then $P_n$ is not
integral by [[path-not-integral]].

(b) If $n \in \{3,4,6\}$, then $C_n$ is integral by [[cycle-small-integral]]. If $n = 5$ or $n \ge 7$, then
$C_n$ has a non-integer eigenvalue by [[cycle-not-integral]]. These cases exhaust $n \ge 3$.

## Notes
The crux is elementary: the eigenvalue $2\cos(\pi/(n+1))$ of $P_n$ lies in $(1,2)$ for $n\ge 3$, and the
eigenvalue $2\cos(2\pi/n)$ of $C_n$ lies in $(1,2)$ for $n \ge 7$ and in $(0,1)$ for $n=5$. The answer does not
depend on any deep theorem about cosines of rational multiples of $\pi$.
