## Statement in my words
For every integer n with 2 <= n <= 20000 there exist positive integers x,y,z (not necessarily distinct) with 4/n = 1/x+1/y+1/z. Finite, bounded claim.

## Attempts to break it
- Re-ran `python3 code/search.py 20000`: prints "all solvable: 2 <= n <= 20000" (about 1 s).
- Imported `represent` and re-verified every returned triple for all n in 2..20000 with an independent integer check 4xyz = n(yz+xz+xy), x,y,z>0. All pass.
- Independent brute force (different method: loop x,y, solve for z) for n = 2..300: every n has a solution.
- Edge cases: n=2, n=3, n=4 (e.g. 1/1... handled), range endpoints 2 and 20000 are included (range(2,N+1)). Mordell hard classes (n = 1 mod 840 etc.) are inside the range and were covered by the same check.

## The proof, step by step
The proof is the computation. The script finds, for each n, a triple, and asserts positivity and the exact identity 4xyz = n(yz+xz+xy) in Python big integers. This is equivalent to 4/n = 1/x+1/y+1/z, so the witness check is self-contained; correctness of the divisor-search heuristic does not matter, since each n is certified by its own verified triple. Loop covers exactly 2..N with N=20000 from the command. Failure returns exit 1 with a message, so success output is meaningful. Minor: the assert would be skipped under `python -O`; the command as given does not use it, and my separate re-check confirms.

## Verdict
pass
