---
kind: computation
title: An explicit n whose two numbers share the divisor D
check: python3 code/counterexample17.py
bounds: exactly the single integer n = 8424432925592889329288197322308900672459420460792433 and the integer D = 8936582237915716659950962253358945635793453256935559; the script checks, in exact integer arithmetic, that n >= 1, D > 1, D divides n^17 + 9, and D divides (n+1)^17 + 9.
---
Let
$$n = 8424432925592889329288197322308900672459420460792433,\qquad D = 8936582237915716659950962253358945635793453256935559.$$
Then $n \ge 1$, $D > 1$, and $D$ divides both $n^{17} + 9$ and $(n+1)^{17} + 9$.

## Notes
This is a computation: it proves exactly the divisibilities listed in `bounds`, and nothing about any other $n$.
$D$ is the resultant $\operatorname{Res}_x(x^{17}+9,\,(x+1)^{17}+9)$ (computed by `code/resultant17.py`), which is a
52-digit integer. The value of $n$ was found as a root mod $D$ by `code/witness17.py`, using that $D$ appears to be
prime; the primality is not used anywhere in the check, which verifies the divisibilities directly.
