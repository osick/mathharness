---
kind: theorem
title: Some n has a common divisor greater than 1 for n^17+9 and (n+1)^17+9
uses: [witness-n]
---
There exists an integer $n \ge 1$ such that the two numbers $n^{17} + 9$ and $(n+1)^{17} + 9$ have a common divisor
greater than $1$. Explicitly, $n = 8424432925592889329288197322308900672459420460792433$ works, with common divisor
$D = 8936582237915716659950962253358945635793453256935559$.

## Proof
Take $n$ and $D$ as in [[witness-n]]. That statement shows $n \ge 1$, $D > 1$, and that $D$ divides both
$n^{17}+9$ and $(n+1)^{17}+9$. Hence the answer to the question is no: the two numbers do have a common divisor
greater than $1$ for this $n$.

## Notes
The question in `PROBLEM.md` asks whether this never happens. It does happen, so the answer is negative. The
"Done when" branch that gives one $n$, a common divisor $>1$, and a check anyone can repeat is what is met here.
Small $n$ show nothing: an exact search over $1 \le n \le 20000$ (`code/search_gcd17.py`) found no common divisor
$>1$, as expected, because the witness is about $10^{54}$.
