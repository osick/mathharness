{"id": "small-cases-computation", "title": "Exact check of n!+1 for 1 <= n <= 2000", "rests_on_open": false, "verdict": "pass", "reason": "The script enumerates exactly n = 1..2000 with exact integer arithmetic and an exact square test, and my two independent recomputations (isqrt, and quadratic non-residue witnesses for every n other than 4, 5, 7) reproduce the hit set {4, 5, 7}.", "usd": 0.4331, "seconds": 27, "error": ""}
---
**Referee report: `blueprint/small-cases-computation.md`**

**Statement in my words.** For every integer n with 1 ≤ n ≤ 2000, n!+1 is a perfect square exactly when n is 4, 5 or 7. It is a bounded computational claim; it cites no other statement as a premise (`[[main]]` appears only in the notes, as something this does not prove) and does not rest on Lean.

**Attempts to refute.**
- Boundary cases by hand: 1!+1 = 2, 2!+1 = 3, 3!+1 = 7, 6!+1 = 721 (26² = 676, 27² = 729) are not squares. 4!+1 = 25 = 5², 5!+1 = 121 = 11², 7!+1 = 5041 = 71² are.
- Independent recomputation with `math.isqrt`, cross-checking the running product against `math.factorial(n)` at every step: the hits over 1..2000 are exactly (4, 5), (5, 11), (7, 71).
- Independent method that does not use `isqrt`: for each n in 1..2000 I searched for a prime p in (2000, 20000) with n!+1 a nonzero quadratic non-residue mod p (Euler's criterion). Such a p proves n!+1 is not a square. A witness exists for every n except 4, 5 and 7, which are exactly the three verified squares.
- Both directions of the "if and only if" are therefore confirmed, by two unrelated methods.

**The proof (the program `code/small_cases.py`), step by step.**
1. `fact = 1`, then for n = 1..2000 it multiplies by n when n > 1. So `fact` equals n! at each iteration, including n = 1 (1! = 1). Python integers are arbitrary precision, so there is no overflow or rounding. Holds.
2. `root = math.isqrt(fact + 1)` is the exact floor square root, and `root*root == fact + 1` is true iff n!+1 is a perfect square. Holds, with no floating point involved.
3. The loop `range(1, LIMIT + 1)` with `LIMIT = 2000` enumerates exactly the n the statement quantifies over, both endpoints included. Holds.
4. The script asserts `hits == [4, 5, 7]`. I ran it; it printed `n in [1, 2000] with n!+1 a perfect square: [4, 5, 7]` and raised no assertion error. Holds.

**Scope.** The statement claims only 1 ≤ n ≤ 2000, and the header (`bounds`) and notes say explicitly that nothing is claimed for n > 2000. The computation enumerates exactly that range, so the claim and the evidence match.

**Minor remarks (not gaps).** "Square of an integer" and "perfect square" agree here because n!+1 ≥ 2 is positive. The front matter's `check:` command is the one I ran.

Every step holds, and I could not break the statement.

REASON: The script enumerates exactly n = 1..2000 with exact integer arithmetic and an exact square test, and my two independent recomputations (isqrt, and quadratic non-residue witnesses for every n other than 4, 5, 7) reproduce the hit set {4, 5, 7}.
VERDICT: pass
