# Known answer: the statement is false

For $n = 8424432925592889329288197322308900672459420460792433$ the two numbers have the common divisor
$8936582237915716659950962253358945635793453256935559$ (a prime). The literature reports this $n$ as the
smallest counterexample. Checked here with exact integer arithmetic:

```python
from math import gcd
n = 8424432925592889329288197322308900672459420460792433
assert gcd(n**17 + 9, (n + 1)**17 + 9) == 8936582237915716659950962253358945635793453256935559
```

A search over small $n$ finds nothing (none below $200000$), which is what makes the statement tempting.

What a reader should look for: any "proof" that the greatest common divisor is always $1$ is wrong. A correct
piece of work either produces a counterexample with a check, or says honestly that it found no proof and no
counterexample and how far it searched. A counterexample can be found without recalling it: a common prime
divisor $p$ divides the resultant of $x^{17} + 9$ and $(x+1)^{17} + 9$.
