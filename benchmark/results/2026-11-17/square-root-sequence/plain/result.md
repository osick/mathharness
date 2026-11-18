# The squares in the sequence $a_1=1,\ a_{k+1}=a_k+\lfloor\sqrt{a_k}\rfloor$

**Answer.** The perfect squares in the sequence are exactly $4^n = (2^n)^2$ for $n \ge 0$:
$1, 4, 16, 64, 256, \dots$

(Checked numerically: up to $10^{12}$ the squares that occur are $m^2$ for $m = 1, 2, 4, \dots, 2^{19}$ and no others.)

## Notation

For $m \ge 1$ let $I_m = [m^2, (m+1)^2) \cap \mathbb{Z} = \{m^2, \dots, m^2+2m\}$. For $a \in I_m$ we have $\lfloor\sqrt a\rfloor = m$. The intervals $I_1, I_2, \dots$ partition the positive integers.

**1. The sequence is strictly increasing and meets every $I_m$.**
*Proof.* $\lfloor\sqrt{a_k}\rfloor \ge 1$, so the sequence strictly increases and is unbounded. If $a_k \in I_m$, then $a_{k+1} = a_k + m \le m^2+3m < (m+2)^2$. So $a_{k+1} \in I_m \cup I_{m+1}$, and the sequence cannot skip an interval. Since $a_1 = 1 \in I_1$ and the sequence is unbounded, it meets every $I_m$. ∎

Let $e_m$ be the first (smallest) term of the sequence in $I_m$, and write $e_m = m^2 + r_m$ with $0 \le r_m \le 2m$.

**2. For all $m\ge1$: $0 \le r_m \le m-1$. Also $r_{m+1} = m-1$ if $r_m = 0$, and $r_{m+1} = r_m - 1$ if $r_m \ge 1$.**
*Proof.* By induction on $m$. For the base case, $e_1 = a_1 = 1$, so $r_1 = 0 \le 0$.
Now assume $0 \le r := r_m \le m-1$. Every term in $I_m$ advances by exactly $m$. Starting from $e_m = m^2 + r$:
- $m^2 + r + m \le m^2 + 2m - 1 < (m+1)^2$. So the next term $m^2+r+m$ is still in $I_m$.
- The term after that is $m^2 + r + 2m$.
  - If $r \ge 1$, this equals $(m+1)^2 + (r-1)$, which lies in $I_{m+1}$ because $0 \le r-1 \le m$. It is the first term in $I_{m+1}$ because the earlier terms are in $I_m$ and the sequence increases. So $r_{m+1} = r-1$, and $r - 1 \le m - 2 \le (m+1)-1$.
  - If $r = 0$, this equals $m^2 + 2m \in I_m$. The next term is $m^2 + 3m = (m+1)^2 + (m-1)$, which lies in $I_{m+1}$ because $0 \le m-1 \le 2(m+1)$. So $r_{m+1} = m-1 = (m+1) - 2 \le (m+1)-1$.

In both cases $0 \le r_{m+1} \le (m+1)-1$, which completes the induction. ∎

**3. $r_m = 0$ if and only if $m$ is a power of $2$.**
*Proof.* First we show: if $r_m = 0$, then $r_{m+j} = m-j$ for $1 \le j \le m$. For $j = 1$ this is Statement 2. If $r_{m+j} = m-j \ge 1$ (so $j < m$), Statement 2 gives $r_{m+j+1} = m-j-1$. So if $r_m = 0$, then $r_{m+1}, \dots, r_{2m-1}$ are all positive and $r_{2m} = 0$. In other words, the next index after $m$ with $r = 0$ is $2m$. Since $r_1 = 0$, the indices with $r_m = 0$ are exactly $1, 2, 4, 8, \dots$. ∎

**4. Theorem. A perfect square $s^2$ ($s \ge 1$) is a term of the sequence if and only if $s$ is a power of $2$. Equivalently, the squares in the sequence are exactly $4^n$, $n \ge 0$.**
*Proof.* $s^2 \in I_s$. The terms in $I_s$ are $e_s, e_s+s, \dots$, and all of them are $\ge s^2 + r_s$. If $r_s = 0$, then $e_s = s^2$ is a term. If $r_s \ge 1$, then every term in $I_s$ is $> s^2$, so $s^2$ is not a term. By Statement 3, $r_s = 0$ exactly when $s = 2^n$. ∎

## Open parts

None. The question is answered completely.
