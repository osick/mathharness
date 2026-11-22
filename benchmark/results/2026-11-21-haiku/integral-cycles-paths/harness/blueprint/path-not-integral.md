---
kind: lemma
title: A path on at least three vertices is not integral
uses: []
---
For every integer $n \ge 3$, the adjacency matrix of the path $P_n$ has the eigenvalue
$\lambda = 2\cos(\pi/(n+1))$, and $\lambda$ is not an integer. Hence $P_n$ is not integral.

## Proof
Let $\theta = \pi/(n+1)$ and put $x_i = \sin(i\theta)$ for $i = 0, 1, \dots, n+1$. Then $x_0 = 0$ and
$x_{n+1} = \sin(\pi) = 0$. The vertices of $P_n$ are $v_1, \dots, v_n$, with $v_i$ adjacent to $v_{i-1}$ and
$v_{i+1}$ when these exist. For $i = 1, \dots, n$ the $i$-th entry of $Ax$, where $x = (x_1,\dots,x_n)^T$, is
$x_{i-1} + x_{i+1}$ with the convention $x_0 = x_{n+1} = 0$, because those terms are absent from the sum exactly
when $v_{i-1}$ or $v_{i+1}$ does not exist. By the addition formula,
$$x_{i-1} + x_{i+1} = \sin((i-1)\theta) + \sin((i+1)\theta) = 2\cos\theta\,\sin(i\theta) = 2\cos\theta\; x_i .$$
So $Ax = \lambda x$ with $\lambda = 2\cos\theta$. The vector $x$ is nonzero because $x_1 = \sin\theta > 0$, as
$0 < \theta < \pi$.

Since $n \ge 3$ we have $n+1 \ge 4$, so $0 < \theta \le \pi/4$. Thus $\cos\theta \ge \cos(\pi/4) = \sqrt2/2$ and
$\cos\theta < 1$, giving $\sqrt2 \le \lambda < 2$. In particular $1 < \lambda < 2$, so $\lambda$ is not an
integer. An integral graph has only integer eigenvalues, so $P_n$ is not integral.

## Notes
The eigenvalue $\lambda$ is only shown to be an eigenvalue; the full spectrum is not needed for this direction.
