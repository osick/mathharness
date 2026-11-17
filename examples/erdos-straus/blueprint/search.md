---
kind: computation
title: Every n up to 20000 is solvable
check: python3 code/search.py 20000
bounds: "every integer n with 2 <= n <= 20000; for each n one representation is found and verified in exact integer arithmetic"
expect: "all solvable"
timeout: 300
---
Every integer $n$ with $2 \le n \le 20000$ is [[solvable]].

## Notes
A sanity check of the conjecture and of the identities above. It says nothing about $n > 20000$.
