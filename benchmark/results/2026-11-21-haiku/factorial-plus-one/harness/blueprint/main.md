---
kind: conjecture
title: Brocard's problem - the only n with n!+1 a perfect square are n = 4, 5, 7
uses: [main-reduction, tail-beyond-2000]
---
The set of positive integers $n$ for which $n!+1$ is the square of an integer is exactly $\{4, 5, 7\}$.

## Notes
This is the answer to the question in `PROBLEM.md`, stated as a conjecture: it is not proved. It is Brocard's
problem (raised by Brocard in 1876 and by Ramanujan in 1913; attributions not yet checked against `refs/`).
The three solutions are $4! + 1 = 25 = 5^2$, $5! + 1 = 121 = 11^2$ and $7! + 1 = 5041 = 71^2$.

What is in the blueprint for it so far: [[square-test-reformulation]] (an exact reformulation as
$n! = 4a(a+1)$), and [[small-cases-computation]] (exactly the solutions 4, 5, 7 for $1 \le n \le 2000$).
Neither reaches a proof for all $n$.

Route, stated as a reduction: [[main-reduction]] shows that the claim follows from the computation up to 2000
together with [[tail-beyond-2000]] (no $n \ge 2001$ works). So the whole route rests on one open statement,
`tail-beyond-2000`, which is the crux. The computation has been pushed to $n \le 5000$
([[tail-2001-5000-computation]], no hits), but no finite search can settle the tail. Any argument must control
$n!$ for all large $n$, which the small-prime and modular checks alone do not do. The reduction is not yet
a proof of this conjecture: it is only the statement that the open tail is all that is missing.
