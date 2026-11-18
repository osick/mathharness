---
kind: theorem
title: The integral cycles and paths
uses: [cycle-eigenvalues, path-eigenvalues]
---
For $n \ge 3$, the cycle $C_n$ is integral if and only if $n \in \{3, 4, 6\}$. For $n \ge 1$, the path $P_n$ is
integral if and only if $n \in \{1, 2\}$. (Integral: every eigenvalue of the adjacency matrix is an integer.)

## Proof
**A fact about $2\cos$.** If $\alpha \in [0, \pi]$ and $2\cos\alpha$ is an integer, then, since
$-2 \le 2\cos\alpha \le 2$, we have $\cos\alpha \in \{-1, -\tfrac12, 0, \tfrac12, 1\}$; as $\cos$ is strictly
decreasing (hence injective) on $[0, \pi]$, this forces $\alpha \in \{0, \pi/3, \pi/2, 2\pi/3, \pi\}$
respectively.

**Cycles.** Let $n \ge 3$. By [[cycle-eigenvalues]] the eigenvalues of $C_n$ are $2\cos(2\pi j/n)$,
$j = 0, \dots, n-1$. In particular $2\cos(2\pi/n)$ (take $j = 1$) is an eigenvalue. If $C_n$ is integral, this
is an integer, and $\alpha = 2\pi/n$ lies in $(0, 2\pi/3] \subset [0,\pi]$; by the fact above,
$\alpha \in \{\pi/3, \pi/2, 2\pi/3\}$ (the values $0$ and $\pi$ lie outside $(0, 2\pi/3]$), i.e.
$n \in \{6, 4, 3\}$. Conversely, the eigenvalues are, by direct evaluation of $2\cos(2\pi j/n)$:
for $n = 3$: $2, -1, -1$; for $n = 4$: $2, 0, -2, 0$; for $n = 6$: $2, 1, -1, -2, -1, 1$. All are integers, so
$C_3, C_4, C_6$ are integral.

**Paths.** Let $n \ge 1$. By [[path-eigenvalues]] the eigenvalues of $P_n$ are $2\cos(\pi j/(n+1))$,
$j = 1, \dots, n$; in particular $2\cos(\pi/(n+1))$ (take $j = 1$) is an eigenvalue. If $P_n$ is integral, this
is an integer, and $\alpha = \pi/(n+1) \in (0, \pi/2] \subset [0, \pi]$; by the fact above,
$\alpha \in \{\pi/3, \pi/2\}$, i.e. $n \in \{2, 1\}$. Conversely, $P_1$ has the single eigenvalue
$2\cos(\pi/2) = 0$, and $P_2$ has the eigenvalues $2\cos(\pi/3) = 1$ and $2\cos(2\pi/3) = -1$; all are
integers, so $P_1$ and $P_2$ are integral.

## Notes
The whole argument rests on the two classical spectra; no number theory (e.g. Niven's theorem) is needed,
because one eigenvalue, $2\cos$ of the smallest angle, already decides integrality. A numerical sanity check is
in `code/spectra.py` (not part of the proof).
