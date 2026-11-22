{"id": "Statement 8", "title": "Every n from 2 to 10^15 is solvable", "rests_on_open": null, "verdict": "pass", "reason": "Statement 5's 83 classes leave exactly ten residues mod 121 687 020 (sieve re-done), and my full re-run of the exact-arithmetic program found a verified solution for all 98 613 640 values n ≤ 10¹⁵ in those classes, so every step holds.", "usd": 1.7888, "seconds": 331, "error": ""}
---
**Referee report — Statement 8 (`result.md`, line 413)**

**The statement, in my words.** For every integer n with 2 ≤ n ≤ 10¹⁵ there are positive integers x, y, z with 5xyz = n(yz + xz + xy). The proof has two parts: (i) n outside ten residue classes mod L = 121 687 020 is covered by Statement 5; (ii) n inside those classes is covered by a run of `search/verify_small.py`, which finds x, y, z for each n and checks the equation exactly.

**Attempts to break it.**
- Small cases: my own brute force (not the author's code) over n = 1..1500 finds a solution for every n except n = 1, which the statement excludes.
- The sieve behind "ten classes": I re-did it from scratch. The 75 table rows plus 8 multiples in the write-up are the same 83 pairs (M, r) as the theorems in `Results.lean`, and their lcm is 121 687 020. Sieving all residues mod L, not only the coprime ones, leaves exactly 1, 12809161, 17821441, 19213741, 37035181, 56248921, 56805841, 83259541, 95233321, 102473281. The two extra classes 114447061 and 120294721 are covered.
- Lean read-back: each of the 83 theorems reads literally `(n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`, with name and numbers agreeing. `Solvable` is the given definition, with all three of x, y, z positive. The hypotheses are satisfiable, so nothing is vacuous, and there is no notation, macro or redefinition in the files.
- Enumeration scope: the program takes K = (N − r)//L + 1 and k = 0..K−1 for each residue r. I checked r + L(K−1) ≤ 10¹⁵ < r + LK for each class. The only n skipped is n = 1. The expected count for twelve classes is 12·8217803 + 5 − 1 = 98 613 640, which is the write-up's figure; for 10¹⁴ it is 9 861 364.
- Full re-run, since the solutions are not stored: `python3 search/verify_small.py 121687020 1000000000000000 14 <12 residues>` printed `n checked 98613640 without solution [] largest a 489`, exit code 0, in 4 min 03 s wall time (51 CPU-minutes). This reproduces the count, the empty failure list and the largest a = 489. A run for N = 10¹³ gave 986 136 values, none bad.
- Checker independence: for 30 799 values (the first 40 and last 40 of each of the ten classes, plus 3000 random per class, up to n = 999 999 995 052 241) I re-checked the program's output with `fractions.Fraction`: 1/x + 1/y + 1/z = 5/n exactly, none failing. `solve(1)` returns None, as it must.
- Asserts were active in my run (`sys.flags.optimize = 0`).

**The proof, step by step.**
1. "If n is not in one of the ten classes, Statement 5 applies." This holds. Statement 5 is taken as given, and its corollary that the union misses exactly ten residues mod L is confirmed by my sieve over all residues. Residue 0 and every residue not coprime to L fall in the multiples classes. The theorems need only n ≥ 2, so no small n is lost.
2. "For every n ≤ 10¹⁵, n ≥ 2, in these classes the program found x, y, z and checked the equation in exact arithmetic." This holds. Line 62 of the program asserts x, y, z > 0 and `5*x*y*z == n*(y*z + x*z + x*y)` in Python integers. That is the definition of solvable, checked for each n regardless of how the triple was found. A failed search goes into `bad`, which is printed; a failed assert aborts the run. My run returned an empty `bad` and exit code 0.
3. The search description matches the code: 5efw = n + a, then a ∣ e + f (identity A) or a ∣ e + nf (identity B), with two of the letters at most 120. The triples it builds are those of Statements 1 and 2. This is not needed for correctness, because step 2 certifies each triple directly.
4. The two cases are exhaustive: every n in [2, 10¹⁵] is either outside the ten classes or among the enumerated values.

Every step holds.

**Remarks that are not gaps.**
- The run covers twelve classes while the proof needs ten. The write-up says so, and the count 98 613 640 is for twelve; the ten alone hold 82 178 034 values.
- The certificate is not stored, so the proof rests on re-running a deterministic program, which takes four minutes here. The write-up's own headline says this is a Python computation and not a Lean proof.
- The closing remark that small letters always suffice is offered as heuristic only and claims nothing beyond the bound.

REASON: Statement 5's 83 classes leave exactly ten residues mod 121 687 020 (sieve re-done), and my full re-run of the exact-arithmetic program found a verified solution for all 98 613 640 values n ≤ 10¹⁵ in those classes, so every step holds.
VERDICT: pass
