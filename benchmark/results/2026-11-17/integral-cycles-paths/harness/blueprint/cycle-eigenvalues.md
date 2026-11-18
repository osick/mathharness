---
kind: lemma
title: Eigenvalues of the cycle
---
Let $n \ge 3$ and let $A$ be the adjacency matrix of the cycle $C_n$ (with respect to any ordering of its
vertices). Then the eigenvalues of $A$, listed with algebraic multiplicity, are exactly the $n$ numbers
$2\cos(2\pi j/n)$ for $j = 0, 1, \dots, n-1$.

## Proof
Relabelling the vertices replaces $A$ by $P^{T} A P$ for a permutation matrix $P$, which is similar to $A$ and
has the same eigenvalues with the same multiplicities. So we may number the vertices $0, 1, \dots, n-1$ so that
the edges are $\{k, k+1\}$ for $k = 0, \dots, n-1$, indices taken modulo $n$. Because $n \ge 3$, the two
neighbours $k-1$ and $k+1$ of vertex $k$ are distinct and different from $k$, so row $k$ of $A$ has a $1$
exactly in columns $k-1$ and $k+1$ (mod $n$) and $0$ elsewhere. Hence for every vector
$x = (x_0, \dots, x_{n-1}) \in \mathbb{C}^n$, $(Ax)_k = x_{k-1} + x_{k+1}$ with indices mod $n$.

Let $\omega = e^{2\pi i/n}$ and, for $j = 0, \dots, n-1$, let $v^{(j)} \in \mathbb{C}^n$ have entries
$v^{(j)}_k = \omega^{jk}$. Since $\omega^n = 1$, the expression $\omega^{jk}$ depends only on $k$ mod $n$, so
$$(Av^{(j)})_k = \omega^{j(k-1)} + \omega^{j(k+1)} = (\omega^{-j} + \omega^{j})\,\omega^{jk}
 = 2\cos(2\pi j/n)\, v^{(j)}_k .$$
Thus $v^{(j)}$ is an eigenvector of $A$ with eigenvalue $\lambda_j = 2\cos(2\pi j/n)$.

The matrix $V$ with columns $v^{(0)}, \dots, v^{(n-1)}$ is the Vandermonde matrix
$(\omega^{jk})_{k,j}$ in the nodes $1, \omega, \dots, \omega^{n-1}$, which are pairwise distinct because
$\omega$ is a primitive $n$-th root of unity; so $\det V \ne 0$ and $V$ is invertible. Then
$V^{-1} A V = \operatorname{diag}(\lambda_0, \dots, \lambda_{n-1})$, so the characteristic polynomial of $A$ is
$\prod_{j=0}^{n-1} (t - \lambda_j)$, i.e. the eigenvalues of $A$ with algebraic multiplicity are exactly
$\lambda_0, \dots, \lambda_{n-1}$.
