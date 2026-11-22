# Result: the squares in the sequence $a_1=1$, $a_{k+1}=a_k+\lfloor\sqrt{a_k}\rfloor$

**Answer.** The perfect squares that occur in the sequence are exactly the powers of $4$:
$$\{\,m^2 : m\text{ occurs as a term}\ \} \;=\; \{\,4^n : n\ge 0\,\} = \{1,4,16,64,256,\dots\}.$$
Equivalently, $m^2$ occurs iff $m$ is a power of $2$. Everything below is proved; nothing is left open.

Notation. Let $(a_k)$ be the sequence. Since $a_{k+1}-a_k=\lfloor\sqrt{a_k}\rfloor\ge 1$, the sequence is strictly increasing, and $a_k\ge k$, so it is unbounded. For $m\ge 1$ let
$$x_m := \min\{a_k : a_k\ge m^2\}, \qquad t_m := x_m - m^2 \ge 0.$$

---

**Lemma 1 (block structure).** For every $m\ge 1$, the terms of the sequence lying in $[m^2,(m+1)^2)$ are exactly
$$x_m,\; x_m+m,\; \dots,\; x_m+Jm$$
for some $J\ge 0$, and $x_{m+1}=x_m+(J+1)m$. In particular $x_{m+1}\equiv x_m \pmod m$.

*Proof.* Let $a_k=x_m$. Suppose a term $c$ lies in $[m^2,(m+1)^2)$. Then $\lfloor\sqrt c\rfloor=m$, so the next term is $c+m$. Hence, starting at $x_m$, the terms are $x_m, x_m+m, x_m+2m,\dots$ for as long as they stay below $(m+1)^2$; each of them is $\ge m^2$ because $x_m\ge m^2$. Since the sequence is strictly increasing and unbounded, there is a last such term $x_m+Jm<(m+1)^2$, and its successor $x_m+(J+1)m$ is the first term $\ge(m+1)^2$, i.e. equals $x_{m+1}$. $\square$

**Lemma 2 (range of $t_m$).** For $m\ge 1$ we have $0\le t_m\le m-1$; for $m\ge 2$ in fact $0\le t_m\le m-2$. Moreover $t_1=0$.

*Proof.* $x_1=1$ since $a_1=1$, so $t_1=0$. For $m\ge 2$, $x_m$ is the first term $\ge m^2$, and it is not $a_1$ (because $1<m^2$), so its predecessor $p$ satisfies $p<m^2$. Then $\lfloor\sqrt p\rfloor\le m-1$, hence
$$m^2\le x_m = p+\lfloor\sqrt p\rfloor \le (m^2-1)+(m-1)=m^2+m-2,$$
giving $0\le t_m\le m-2$.

For the bound $t_{m+1}\le m-1$, which is the same statement with $m+1$ in place of $m$ and works for every $m\ge1$: apply the argument in Lemma 1. The last term $y$ of block $m$ (the last term $<(m+1)^2$) satisfies $y\ge m^2$ and $y<(m+1)^2$, so $\lfloor\sqrt y\rfloor = m$ and $x_{m+1}=y+m\le (m+1)^2-1+m = (m+1)^2+m-1$. Hence $t_{m+1}\le m-1$. $\square$

(Lemma 2 for $m\ge2$ is the same as "$t_m\le m-2$"; the two bounds together give $0\le t_m\le m-1$ for all $m\ge 1$, which is all that is used below.)

**Lemma 3 (residue recurrence).** For every $m\ge 1$,
$$t_{m+1}\equiv t_m-1 \pmod m .$$

*Proof.* By Lemma 1, $x_{m+1}\equiv x_m \pmod m$. Since $x_m=m^2+t_m$ and $m^2\equiv 0$, we have $x_m\equiv t_m$. Since $x_{m+1}=(m+1)^2+t_{m+1}$ and $(m+1)^2=m^2+2m+1\equiv 1\pmod m$, we have $x_{m+1}\equiv 1+t_{m+1}$. Therefore $1+t_{m+1}\equiv t_m$, i.e. $t_{m+1}\equiv t_m-1\pmod m$. $\square$

**Corollary 4 (exact recurrence).** For every $m\ge 1$, using Lemma 2 (so $0\le t_m\le m-1$, and $0\le t_{m+1}\le m-1$):
$$t_{m+1}=\begin{cases} t_m-1, & t_m\ge 1,\\ m-1, & t_m=0.\end{cases}$$

*Proof.* The residues mod $m$ are represented uniquely in $\{0,1,\dots,m-1\}$, and $t_{m+1}$ is such a representative, so it is determined by its residue class.
- If $t_m\ge 1$, then $t_m-1\in\{0,\dots,m-2\}\subseteq\{0,\dots,m-1\}$ is a representative of $t_m-1 \pmod m$, hence $t_{m+1}=t_m-1$.
- If $t_m=0$, then $t_m-1\equiv -1\equiv m-1\pmod m$, and $m-1\in\{0,\dots,m-1\}$, so $t_{m+1}=m-1$. $\square$

**Lemma 5 (a square is a term iff $t_m=0$).** For $m\ge1$, $m^2$ occurs in the sequence if and only if $t_m=0$.

*Proof.* If $m^2=a_k$ is a term, then $a_k\ge m^2$, so $x_m\le m^2$; also $x_m\ge m^2$ by definition, so $x_m=m^2$ and $t_m=0$. Conversely, if $t_m=0$ then $x_m=m^2$ is a term. $\square$

---

**Theorem.** $t_m=0$ if and only if $m$ is a power of $2$. Consequently, the perfect squares occurring in the sequence are exactly $4^n$, $n\ge 0$.

*Proof.* Let $m\ge 1$ with $t_m=0$. We claim
$$t_{m+j}=m-j\quad\text{for } 1\le j\le m. \tag{$*$}$$
Induction on $j$. For $j=1$: $t_m=0$, so by Corollary 4, $t_{m+1}=m-1$. Suppose $(*)$ holds for some $j$ with $1\le j\le m-1$. Then $t_{m+j}=m-j\ge 1$, so by Corollary 4, $t_{m+j+1}=m-j-1$, which is $(*)$ for $j+1$.

By $(*)$ with $j=m$, $t_{2m}=0$. Also by $(*)$, for $1\le j\le m-1$ we have $t_{m+j}=m-j\ge 1$, so there is no zero strictly between $m$ and $2m$. Hence:

> If $t_m=0$, then $2m$ is the next index after $m$ with $t_{2m}=0$, and no index in between has $t=0$.

Since $t_1=0$, induction gives that the set $Z:=\{m\ge 1: t_m=0\}$ is exactly $\{1,2,4,8,\dots\}=\{2^n:n\ge 0\}$: starting from $1\in Z$, the successive elements of $Z$ are $2,4,8,\dots$ and there are no others.

By Lemma 5, $m^2$ occurs in the sequence iff $m\in Z$, i.e. iff $m=2^n$, i.e. iff $m^2=4^n$. $\blacksquare$

---

**Explicit description of the first elements.** With $m=2^n$ the square $4^n$ occurs; the proof also shows the next square in the sequence after $4^n$ is $4^{n+1}$, since $Z$ has no element between $2^n$ and $2^{n+1}$. Consistency check against the data: $x_2=4$, $x_3=10$ ($t_3=1$), $x_4=16$ ($t_4=0$), $x_5=28$, $x_6=38$, $x_7=50$, $x_8=64$, matching the sequence $1,2,3,4,6,8,10,13,16,20,24,28,33,38,44,50,57,64,\dots$

**Numerical verification (supporting, not part of the proof).** A Python run over all $m<3\cdot10^6$ confirmed: $0\le t_m\le m-2$ for $m\ge 2$; $x_m=m^2+t_m$ with $x_m$ the first term $\ge m^2$; the recurrence of Corollary 4 holds for all $m$ in that range; and $\{m<3\cdot 10^6 : t_m=0\}=\{1,2,4,\dots,2^{21}\}$. The proof above does not depend on this check: every step is proved for all $m$.

**Open problems.** None for the question as posed. The set of perfect squares occurring in the sequence is determined as $\{4^n : n\ge 0\}$, with a complete proof that each $4^n$ occurs and no other square does.
