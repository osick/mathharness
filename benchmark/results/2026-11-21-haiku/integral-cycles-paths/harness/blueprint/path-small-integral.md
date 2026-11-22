---
kind: lemma
title: The paths P_1 and P_2 are integral
uses: []
---
The path $P_1$ and the path $P_2$ are integral: the adjacency matrix of $P_1$ has only the eigenvalue $0$, and
the adjacency matrix of $P_2$ has exactly the eigenvalues $1$ and $-1$.

## Proof
The adjacency matrix of $P_1$ is the $1\times1$ zero matrix $(0)$, whose only eigenvalue is $0$.
The adjacency matrix of $P_2$ is $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Its characteristic
polynomial is $\lambda^2 - 1$, so its eigenvalues are $1$ and $-1$. Both are integers.

## Notes
This is the whole of the small-path case of the goal.
