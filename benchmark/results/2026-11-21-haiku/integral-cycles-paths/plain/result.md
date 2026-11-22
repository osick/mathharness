# Result: integral cycles and paths

Notation. $A_G$ is the adjacency matrix of a graph $G$. $C_n$ ($n\ge 3$) has vertices $0,\dots,n-1$ with
$j\sim j\pm1 \pmod n$. $P_n$ ($n\ge 1$) has vertices $1,\dots,n$ with $j\sim j+1$.

**Answer.** $C_n$ is integral if and only if $n\in\{3,4,6\}$. $P_n$ is integral if and only if $n\in\{1,2\}$.

---

**Lemma 1 (spectrum of $C_n$).** For $n\ge 3$ and $k=0,\dots,n-1$, the number $2\cos(2\pi k/n)$ is an eigenvalue of $A_{C_n}$, and these $n$ values (with multiplicity) are the whole spectrum.

*Proof.* Let $\omega=e^{2\pi i/n}$ and $v_k=(\omega^{jk})_{j=0}^{n-1}\in\mathbb C^n$. Indices are taken mod $n$; this is consistent because $\omega^n=1$. Row $j$ of $A v_k$ is
$$(v_k)_{j-1}+(v_k)_{j+1}=\omega^{(j-1)k}+\omega^{(j+1)k}=(\omega^{k}+\omega^{-k})\,\omega^{jk}=2\cos(2\pi k/n)\,(v_k)_j .$$
So $v_k$ is an eigenvector with eigenvalue $2\cos(2\pi k/n)$. The vectors $v_0,\dots,v_{n-1}$ are pairwise orthogonal under the Hermitian inner product, since $\sum_j \omega^{j(k-l)}=0$ when $k\not\equiv l \pmod n$. They are nonzero, so they form a basis of $\mathbb C^n$ of eigenvectors. This gives the full spectrum. $\square$

**Lemma 2 (spectrum of $P_n$, one eigenvalue).** For $n\ge1$, the number $2\cos\big(\pi/(n+1)\big)$ is an eigenvalue of $A_{P_n}$.

*Proof.* Put $\theta=\pi/(n+1)$ and $x_j=\sin(j\theta)$ for $0\le j\le n+1$. Then $x_0=0$ and $x_{n+1}=\sin\pi=0$. For $1\le j\le n$, the neighbours of $j$ in $P_n$ contribute $x_{j-1}+x_{j+1}$, where the boundary terms $x_0$ and $x_{n+1}$ are zero and so are absent from the sum. Hence
$$(A x)_j = x_{j-1}+x_{j+1}=\sin((j-1)\theta)+\sin((j+1)\theta)=2\cos\theta\,\sin(j\theta)=2\cos\theta\; x_j .$$
The vector $(x_1,\dots,x_n)$ is nonzero, since $x_1=\sin\theta>0$. $\square$

(Remark: the same orthogonality argument applied to $\sin(jk\pi/(n+1))$ shows the full spectrum is $\{2\cos(k\pi/(n+1)):1\le k\le n\}$. Only the eigenvalue in Lemma 2 is needed below.)

---

**Theorem 1.** $C_n$ is integral if and only if $n\in\{3,4,6\}$.

*Proof.* ($\Rightarrow$) Suppose $C_n$ is integral. By Lemma 1 the eigenvalue with $k=1$ is $\lambda=2\cos\theta$ with $\theta=2\pi/n$, so $\lambda$ must be an integer. Note $\theta\in(0,2\pi/3]$ for $n\ge 3$.

- If $n\ge 7$, then $0<\theta<\pi/3$, so $1/2<\cos\theta<1$ and $1<\lambda<2$. No integer lies there.
- If $n=5$, then $\theta=2\pi/5=72^\circ$. Since $60^\circ<72^\circ<90^\circ$, we have $0<\cos\theta<1/2$, so $0<\lambda<1$. No integer lies there.

Hence $n\in\{3,4,6\}$ (the remaining cases $n=3,4,6$ are $\theta=120^\circ,90^\circ,60^\circ$).

($\Leftarrow$) By Lemma 1, the spectra are:

- $n=3$: $2\cos 0,\,2\cos(2\pi/3),\,2\cos(4\pi/3)=\{2,-1,-1\}$.
- $n=4$: $2\cos(k\pi/2)$ for $k=0,1,2,3$ gives $\{2,0,-2,0\}$.
- $n=6$: $2\cos(k\pi/3)$ for $k=0,\dots,5$ gives $\{2,1,-1,-2,-1,1\}$.

All are integers. $\square$

---

**Theorem 2.** $P_n$ is integral if and only if $n\in\{1,2\}$.

*Proof.* ($\Rightarrow$) Suppose $n\ge 3$. By Lemma 2, $\lambda=2\cos\theta$ with $\theta=\pi/(n+1)$ is an eigenvalue. Since $n+1\ge 4$, we have $0<\theta\le\pi/4$, so $\cos\theta\in[\sqrt2/2,\,1)$ and $\lambda\in[\sqrt2,\,2)\subset(1,2)$. No integer lies in this interval, so $P_n$ is not integral.

($\Leftarrow$) $P_1$ has the single eigenvalue $0$. $P_2$ has $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ with characteristic polynomial $x^2-1$, so its eigenvalues are $\pm1$. Both are integers. $\square$

Sanity checks: $P_3$ has eigenvalues $\pm\sqrt2,0$ and $P_4$ has $\pm\varphi,\pm\varphi^{-1}$ with $\varphi=(1+\sqrt5)/2$. Both are non-integral, as the theorem says. The cycles $C_5$ (eigenvalues $2$, $(\sqrt5-1)/2$ twice, $-\varphi$ twice) and $C_7$ are excluded by Theorem 1.

---

**Verification performed.**

- The closed forms in Lemmas 1 and 2 were evaluated numerically in Python for $3\le n\le 14$ (cycles) and $1\le n\le 14$ (paths). The integrality test agreed with Theorems 1 and 2: the integral cases were exactly $C_3,C_4,C_6$ and $P_1,P_2$.
- An independent eigen-solver was not run, because numpy is not installed in this environment. The proofs above do not depend on the numerics. Each eigenvector was checked by hand.
- Lean was not used.

---

**Remaining unproved or open.** Nothing. Both sets are determined and proved in full:
$\{n\ge 3: C_n \text{ integral}\}=\{3,4,6\}$ and $\{n\ge 1: P_n \text{ integral}\}=\{1,2\}$.
