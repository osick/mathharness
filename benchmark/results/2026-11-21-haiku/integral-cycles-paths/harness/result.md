# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## The spectrum of the cycle C_n [cycle-eigenvalues] - reviewed

Let $n \ge 3$ and let $A$ be the adjacency matrix of $C_n$. Then the characteristic polynomial of $A$ is
$$\det(\lambda I - A) = \prod_{j=0}^{n-1} \bigl(\lambda - 2\cos(2\pi j/n)\bigr).$$
In particular, the eigenvalues of $C_n$, counted with multiplicity, are exactly the numbers $2\cos(2\pi j/n)$
for $j = 0, 1, \dots, n-1$. For $j=1$, the number $2\cos(2\pi/n)$ is an eigenvalue of $C_n$.

**Proof.** Label the vertices of $C_n$ by $k \in \mathbb{Z}/n\mathbb{Z}$, so that $k$ is adjacent to $k-1$ and $k+1$. Since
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

## The cycles C_5 and C_n for n >= 7 are not integral [cycle-not-integral] - reviewed

Let $n = 5$ or $n \ge 7$. Then $2\cos(2\pi/n)$ is an eigenvalue of $C_n$ that is not an integer. Hence $C_n$ is
not integral.

**Proof.** By [[cycle-eigenvalues]], $\lambda = 2\cos(2\pi/n)$ is an eigenvalue of $C_n$.

If $n = 5$, then $2\pi/5$ lies strictly between $\pi/3$ and $\pi/2$. On $(\pi/3,\pi/2)$ the cosine is strictly
between $0$ and $1/2$, so $0 < \lambda < 1$ and $\lambda$ is not an integer.

If $n \ge 7$, then $0 < 2\pi/n \le 2\pi/7 < \pi/3$. Since $\cos$ is strictly decreasing on $(0,\pi)$ and
$\cos(\pi/3) = 1/2$, we get $\cos(2\pi/n) > 1/2$, so $\lambda > 1$. Also $0 < 2\pi/n < \pi$ gives
$\cos(2\pi/n) < 1$, so $\lambda < 2$. Thus $1 < \lambda < 2$ and $\lambda$ is not an integer.

In both cases $C_n$ has a non-integer eigenvalue, so it is not integral.

## The cycles C_3, C_4 and C_6 are integral [cycle-small-integral] - reviewed

The cycles $C_3$, $C_4$ and $C_6$ are integral. Their adjacency eigenvalues are: for $C_3$, $2, -1, -1$; for $C_4$,
$2, 0, 0, -2$; for $C_6$, $2, 1, 1, -1, -1, -2$.

**Proof.** By [[cycle-eigenvalues]], the eigenvalues of $C_n$ are $2\cos(2\pi j/n)$ for $j = 0,\dots,n-1$.

For $n=3$: $2\cos 0 = 2$, $2\cos(2\pi/3) = -1$, $2\cos(4\pi/3) = -1$.

For $n=4$: $2\cos 0 = 2$, $2\cos(\pi/2) = 0$, $2\cos\pi = -2$, $2\cos(3\pi/2) = 0$.

For $n=6$: $2\cos 0 = 2$, $2\cos(\pi/3) = 1$, $2\cos(2\pi/3) = -1$, $2\cos\pi = -2$,
$2\cos(4\pi/3) = -1$, $2\cos(5\pi/3) = 1$.

Every listed number is an integer, so each of these cycles is integral.

## A path on at least three vertices is not integral [path-not-integral] - reviewed

For every integer $n \ge 3$, the adjacency matrix of the path $P_n$ has the eigenvalue
$\lambda = 2\cos(\pi/(n+1))$, and $\lambda$ is not an integer. Hence $P_n$ is not integral.

**Proof.** Let $\theta = \pi/(n+1)$ and put $x_i = \sin(i\theta)$ for $i = 0, 1, \dots, n+1$. Then $x_0 = 0$ and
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

## The paths P_1 and P_2 are integral [path-small-integral] - reviewed

The path $P_1$ and the path $P_2$ are integral: the adjacency matrix of $P_1$ has only the eigenvalue $0$, and
the adjacency matrix of $P_2$ has exactly the eigenvalues $1$ and $-1$.

**Proof.** The adjacency matrix of $P_1$ is the $1\times1$ zero matrix $(0)$, whose only eigenvalue is $0$.
The adjacency matrix of $P_2$ is $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Its characteristic
polynomial is $\lambda^2 - 1$, so its eigenvalues are $1$ and $-1$. Both are integers.

## Integral cycles and paths [main] - reviewed

(a) For an integer $n \ge 1$, the path $P_n$ is integral if and only if $n \in \{1, 2\}$.
(b) For an integer $n \ge 3$, the cycle $C_n$ is integral if and only if $n \in \{3, 4, 6\}$.

**Proof.** (a) If $n \in \{1,2\}$, then $P_n$ is integral by [[path-small-integral]]. If $n \ge 3$, then $P_n$ is not
integral by [[path-not-integral]].

(b) If $n \in \{3,4,6\}$, then $C_n$ is integral by [[cycle-small-integral]]. If $n = 5$ or $n \ge 7$, then
$C_n$ has a non-integer eigenvalue by [[cycle-not-integral]]. These cases exhaust $n \ge 3$.

