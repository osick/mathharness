---
kind: lemma
title: Eigenvalues of the path
---
Let $n \ge 1$ and let $A$ be the adjacency matrix of the path $P_n$ (with respect to any ordering of its
vertices). Then the eigenvalues of $A$, listed with algebraic multiplicity, are exactly the $n$ numbers
$2\cos(\pi j/(n+1))$ for $j = 1, \dots, n$; each has multiplicity one.

## Proof
As for any graph, relabelling the vertices replaces $A$ by a matrix similar to it, so we may number the
vertices $1, \dots, n$ so that the edges are $\{k, k+1\}$ for $k = 1, \dots, n-1$. (For $n = 1$ there are no
edges and $A = (0)$.) For $x = (x_1, \dots, x_n) \in \mathbb{R}^n$ put $x_0 = x_{n+1} = 0$; then
$(Ax)_k = x_{k-1} + x_{k+1}$ for every $k = 1, \dots, n$, since row $k$ of $A$ has a $1$ exactly in the columns of
the neighbours of $k$, which are those of $k-1, k+1$ that lie in $\{1, \dots, n\}$.

Fix $j \in \{1, \dots, n\}$, put $\theta = \pi j/(n+1)$ and $x_k = \sin(k\theta)$ for $k = 0, \dots, n+1$. Then
$x_0 = \sin 0 = 0$ and $x_{n+1} = \sin(\pi j) = 0$, consistent with the convention above, and by the identity
$\sin((k-1)\theta) + \sin((k+1)\theta) = 2\cos\theta \sin(k\theta)$ we get $(Ax)_k = 2\cos\theta\, x_k$ for
$k = 1, \dots, n$. The vector $x$ is nonzero, because $x_1 = \sin\theta > 0$ as $0 < \theta < \pi$. So
$\mu_j = 2\cos(\pi j/(n+1))$ is an eigenvalue of $A$.

The angles $\pi j/(n+1)$, $j = 1, \dots, n$, are pairwise distinct and lie in $(0, \pi)$, where $\cos$ is
strictly decreasing; so $\mu_1, \dots, \mu_n$ are $n$ pairwise distinct eigenvalues of the $n \times n$ matrix
$A$. The characteristic polynomial of $A$ has degree $n$ and each $\mu_j$ as a root, so it equals
$\prod_{j=1}^{n}(t - \mu_j)$: these are all the eigenvalues, each of multiplicity one.
