# Integral cycles and paths

**Answer.** $C_n$ ($n\ge 3$) is integral iff $n\in\{3,4,6\}$. $P_n$ ($n\ge1$) is integral iff $n\in\{1,2\}$.

Throughout, $A$ is a real symmetric $n\times n$ matrix, so it has $n$ real eigenvalues counted with
multiplicity. If we find $n$ linearly independent eigenvectors $x^{(1)},\dots,x^{(n)}$ with eigenvalues
$\lambda_1,\dots,\lambda_n$, then $A$ is diagonalised by the matrix with these columns, so
$\lambda_1,\dots,\lambda_n$ is exactly the spectrum with multiplicities.

## Statement 1 (spectrum of the cycle)
For $n\ge3$ the eigenvalues of $C_n$ are $2\cos(2\pi k/n)$, $k=0,1,\dots,n-1$.

*Proof.* Label the vertices $0,\dots,n-1$ with $j\sim j\pm1 \pmod n$. Let $\omega=e^{2\pi i/n}$ and for
$k=0,\dots,n-1$ let $x^{(k)}_j=\omega^{jk}$ (indices mod $n$; well defined since $\omega^n=1$). Then
$(Ax^{(k)})_j = \omega^{(j-1)k}+\omega^{(j+1)k} = (\omega^{k}+\omega^{-k})\,\omega^{jk}$, so $x^{(k)}$ is
an eigenvector (over $\mathbb C$) with eigenvalue $\omega^k+\omega^{-k}=2\cos(2\pi k/n)$. The matrix
$(\omega^{jk})_{j,k}$ is a Vandermonde matrix in the distinct numbers $1,\omega,\dots,\omega^{n-1}$, hence
invertible, so the $x^{(k)}$ are linearly independent and the list is the full spectrum. ∎

## Statement 2 (spectrum of the path)
For $n\ge1$ the eigenvalues of $P_n$ are $2\cos(\pi k/(n+1))$, $k=1,\dots,n$, each simple.

*Proof.* Vertices $1,\dots,n$, $j\sim j\pm1$. Put $\theta_k=\pi k/(n+1)$ and $x^{(k)}_j=\sin(j\theta_k)$ for
$j=0,\dots,n+1$; note $x^{(k)}_0=0$ and $x^{(k)}_{n+1}=\sin(\pi k)=0$. For $1\le j\le n$,
$(Ax^{(k)})_j = x^{(k)}_{j-1}+x^{(k)}_{j+1}$ (with the boundary terms equal to $0$, which is exactly the
convention needed at $j=1$ and $j=n$) $=\sin((j-1)\theta_k)+\sin((j+1)\theta_k)=2\cos\theta_k\sin(j\theta_k)$.
The vector $(x^{(k)}_1,\dots,x^{(k)}_n)$ is nonzero since $x^{(k)}_1=\sin\theta_k>0$ ($0<\theta_k<\pi$).
So $2\cos\theta_k$ is an eigenvalue. As $0<\theta_1<\dots<\theta_n<\pi$ and $\cos$ is strictly decreasing
on $[0,\pi]$, these $n$ eigenvalues are distinct, so their eigenvectors are linearly independent and this
is the full spectrum. ∎

## Statement 3
$C_3, C_4, C_6$ are integral.

*Proof.* By Statement 1: $C_3$ has spectrum $2,-1,-1$ ($2\cos(2\pi/3)=-1$); $C_4$ has $2,0,-2,0$;
$C_6$ has $2,1,-1,-2,-1,1$ ($2\cos(\pi/3)=1$, $2\cos(2\pi/3)=-1$, $2\cos\pi=-2$). ∎

## Statement 4
If $n\ge3$ and $n\notin\{3,4,6\}$ then $C_n$ is not integral.

*Proof.* By Statement 1, $\lambda=2\cos(2\pi/n)$ is an eigenvalue. Since $n\ge3$, $\alpha=2\pi/n\in(0,2\pi/3]$,
and since $\cos$ is strictly decreasing on $[0,\pi]$, $\lambda\in[2\cos(2\pi/3),2\cos 0)=[-1,2)$. If $\lambda$
were an integer, then $\lambda\in\{-1,0,1\}$, i.e. $\cos\alpha\in\{-1/2,0,1/2\}$, and by injectivity of
$\cos$ on $[0,\pi]$, $\alpha\in\{2\pi/3,\pi/2,\pi/3\}$, i.e. $n\in\{3,4,6\}$. Hence for other $n$, $\lambda$
is not an integer. ∎

## Statement 5
$P_1$ and $P_2$ are integral; $P_n$ is not integral for $n\ge3$.

*Proof.* $P_1$ has adjacency matrix $(0)$, eigenvalue $0$. $P_2$ has spectrum $2\cos(\pi/3)=1$,
$2\cos(2\pi/3)=-1$. For $n\ge3$, Statement 2 gives the eigenvalue $\lambda=2\cos(\pi/(n+1))$ with
$\pi/(n+1)\in(0,\pi/4]$, so $\lambda\in[2\cos(\pi/4),2)=[\sqrt2,2)$. Since $1<\sqrt2$, this interval contains no
integer, so $\lambda\notin\mathbb Z$. ∎

## Conclusion
Statements 3–5 show: $C_n$ is integral exactly for $n\in\{3,4,6\}$, and $P_n$ is integral exactly for
$n\in\{1,2\}$. Nothing remains open. (Sanity check: `chk.py` computes characteristic polynomials exactly
over $\mathbb Q$ for $n\le20$ and counts integer roots; it reproduces exactly these sets.)
