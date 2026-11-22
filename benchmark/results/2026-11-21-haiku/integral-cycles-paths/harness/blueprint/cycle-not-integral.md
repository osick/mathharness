---
kind: lemma
title: The cycles C_5 and C_n for n >= 7 are not integral
uses: [cycle-eigenvalues]
---
Let $n = 5$ or $n \ge 7$. Then $2\cos(2\pi/n)$ is an eigenvalue of $C_n$ that is not an integer. Hence $C_n$ is
not integral.

## Proof
By [[cycle-eigenvalues]], $\lambda = 2\cos(2\pi/n)$ is an eigenvalue of $C_n$.

If $n = 5$, then $2\pi/5$ lies strictly between $\pi/3$ and $\pi/2$. On $(\pi/3,\pi/2)$ the cosine is strictly
between $0$ and $1/2$, so $0 < \lambda < 1$ and $\lambda$ is not an integer.

If $n \ge 7$, then $0 < 2\pi/n \le 2\pi/7 < \pi/3$. Since $\cos$ is strictly decreasing on $(0,\pi)$ and
$\cos(\pi/3) = 1/2$, we get $\cos(2\pi/n) > 1/2$, so $\lambda > 1$. Also $0 < 2\pi/n < \pi$ gives
$\cos(2\pi/n) < 1$, so $\lambda < 2$. Thus $1 < \lambda < 2$ and $\lambda$ is not an integer.

In both cases $C_n$ has a non-integer eigenvalue, so it is not integral.

## Notes
Together with [[cycle-small-integral]], this settles every $n \ge 3$.
