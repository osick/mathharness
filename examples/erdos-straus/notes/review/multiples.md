## Statement in my words
For every integer n >= 2 that is solvable (4/n = 1/x+1/y+1/z, x,y,z positive integers) and every integer k >= 1, kn is solvable. kn >= 2 is needed for "solvable" to apply, and holds.

## Attempts to break it
- k = 1: kn = n, trivially solvable. Boundary case fine.
- n = 2 (4/2 = 1/1+1/2+1/2), k = 3: 4/6 = 1/3+1/6+1/6, true. Scaling works exactly.
- Concern: does the definition demand distinctness or a bound on x,y,z? No: "not necessarily distinct", positive integers only; kx,ky,kz are positive integers.
- Concern: k not an integer or k = 0? The statement says integer k >= 1, so kn >= n >= 2.

## The proof, step by step
1. Take x,y,z from solvability of n. Valid by definition.
2. Divide 4/n = 1/x+1/y+1/z by k: 4/(kn) = 1/(kx)+1/(ky)+1/(kz). Valid since k != 0.
3. kx,ky,kz are positive integers, as products of positive integers.
4. kn >= n >= 2 since k >= 1, so kn lies in the range of the definition. Hence kn is solvable.
Every step is justified; only the definition of solvable is used.

## Verdict
pass
