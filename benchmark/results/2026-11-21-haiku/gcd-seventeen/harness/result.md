# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## An explicit n whose two numbers share the divisor D [witness-n] - verified (re-run)

Let
$$n = 8424432925592889329288197322308900672459420460792433,\qquad D = 8936582237915716659950962253358945635793453256935559.$$
Then $n \ge 1$, $D > 1$, and $D$ divides both $n^{17} + 9$ and $(n+1)^{17} + 9$.

**Proof.** (none)

## Some n has a common divisor greater than 1 for n^17+9 and (n+1)^17+9 [main] - reviewed

There exists an integer $n \ge 1$ such that the two numbers $n^{17} + 9$ and $(n+1)^{17} + 9$ have a common divisor
greater than $1$. Explicitly, $n = 8424432925592889329288197322308900672459420460792433$ works, with common divisor
$D = 8936582237915716659950962253358945635793453256935559$.

**Proof.** Take $n$ and $D$ as in [[witness-n]]. That statement shows $n \ge 1$, $D > 1$, and that $D$ divides both
$n^{17}+9$ and $(n+1)^{17}+9$. Hence the answer to the question is no: the two numbers do have a common divisor
greater than $1$ for this $n$.

