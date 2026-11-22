---
kind: lemma
title: The cycles C_3, C_4 and C_6 are integral
uses: [cycle-eigenvalues]
---
The cycles $C_3$, $C_4$ and $C_6$ are integral. Their adjacency eigenvalues are: for $C_3$, $2, -1, -1$; for $C_4$,
$2, 0, 0, -2$; for $C_6$, $2, 1, 1, -1, -1, -2$.

## Proof
By [[cycle-eigenvalues]], the eigenvalues of $C_n$ are $2\cos(2\pi j/n)$ for $j = 0,\dots,n-1$.

For $n=3$: $2\cos 0 = 2$, $2\cos(2\pi/3) = -1$, $2\cos(4\pi/3) = -1$.

For $n=4$: $2\cos 0 = 2$, $2\cos(\pi/2) = 0$, $2\cos\pi = -2$, $2\cos(3\pi/2) = 0$.

For $n=6$: $2\cos 0 = 2$, $2\cos(\pi/3) = 1$, $2\cos(2\pi/3) = -1$, $2\cos\pi = -2$,
$2\cos(4\pi/3) = -1$, $2\cos(5\pi/3) = 1$.

Every listed number is an integer, so each of these cycles is integral.

## Notes
These three are the only cycles with $n\ge3$ that are integral; see [[main]].
