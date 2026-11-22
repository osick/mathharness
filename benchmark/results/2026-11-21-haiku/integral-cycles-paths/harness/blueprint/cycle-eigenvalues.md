---
kind: lemma
title: The spectrum of the cycle C_n
uses: []
---
Let $n \ge 3$ and let $A$ be the adjacency matrix of $C_n$. Then the characteristic polynomial of $A$ is
$$\det(\lambda I - A) = \prod_{j=0}^{n-1} \bigl(\lambda - 2\cos(2\pi j/n)\bigr).$$
In particular, the eigenvalues of $C_n$, counted with multiplicity, are exactly the numbers $2\cos(2\pi j/n)$
for $j = 0, 1, \dots, n-1$. For $j=1$, the number $2\cos(2\pi/n)$ is an eigenvalue of $C_n$.

## Proof
Label the vertices of $C_n$ by $k \in \mathbb{Z}/n\mathbb{Z}$, so that $k$ is adjacent to $k-1$ and $k+1$. Since
$n \ge 3$, these two neighbours are distinct and $A$ has exactly the entries $A_{k,k\pm1} = 1$ (indices mod $n$) and
zeros elsewhere.

Let $\omega = e^{2\pi i/n}$. For $j \in \{0,\dots,n-1\}$ define $y^{(j)} \in \mathbb{C}^n$ by $y^{(j)}_k = \omega^{jk}$
for $k = 0,\dots,n-1$. This is well defined on $\mathbb{Z}/n\mathbb{Z}$ because $\omega^{jn} = 1$. Then
$$(Ay^{(j)})_k = y^{(j)}_{k-1} + y^{(j)}_{k+1} = \omega^{jk}(\omega^{-j} + \omega^{j}) = 2\cos(2\pi j/n)\, y^{(j)}_k,$$
so $y^{(j)}$ is an eigenvector of $A$ with eigenvalue $2\cos(2\pi j/n)$ (note $\omega^{-j}+\omega^j = 2\cos(2\pi j/n)$).

The $n$ vectors $y^{(0)},\dots,y^{(n-1)}$ are linearly independent. The matrix $V = (\omega^{jk})_{k,j}$ is a
Vandermonde matrix in the nodes $\omega^0, \dots, \omega^{n-1}$, which are pairwise distinct because $\omega$ is a
primitive $n$-th root of unity; so $\det V \ne 0$. Hence $A = V D V^{-1}$ with $D = \operatorname{diag}(2\cos(2\pi j/n))_j$,
and $\det(\lambda I - A) = \det(\lambda I - D)$ gives the displayed product.

## Notes
This is the standard spectrum of the cycle. The case $j=1$ is used by [[cycle-not-integral]].
