# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## Eigenvalues of the cycle [cycle-eigenvalues] - reviewed

Let $n \ge 3$ and let $A$ be the adjacency matrix of the cycle $C_n$ (with respect to any ordering of its
vertices). Then the eigenvalues of $A$, listed with algebraic multiplicity, are exactly the $n$ numbers
$2\cos(2\pi j/n)$ for $j = 0, 1, \dots, n-1$.

**Proof.** Relabelling the vertices replaces $A$ by $P^{T} A P$ for a permutation matrix $P$, which is similar to $A$ and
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

## Eigenvalues of the path [path-eigenvalues] - reviewed

Let $n \ge 1$ and let $A$ be the adjacency matrix of the path $P_n$ (with respect to any ordering of its
vertices). Then the eigenvalues of $A$, listed with algebraic multiplicity, are exactly the $n$ numbers
$2\cos(\pi j/(n+1))$ for $j = 1, \dots, n$; each has multiplicity one.

**Proof.** As for any graph, relabelling the vertices replaces $A$ by a matrix similar to it, so we may number the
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

## The integral cycles and paths [main] - reviewed

For $n \ge 3$, the cycle $C_n$ is integral if and only if $n \in \{3, 4, 6\}$. For $n \ge 1$, the path $P_n$ is
integral if and only if $n \in \{1, 2\}$. (Integral: every eigenvalue of the adjacency matrix is an integer.)

**Proof.** **A fact about $2\cos$.** If $\alpha \in [0, \pi]$ and $2\cos\alpha$ is an integer, then, since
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

