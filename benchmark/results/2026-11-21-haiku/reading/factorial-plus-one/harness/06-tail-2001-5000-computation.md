{"id": "tail-2001-5000-computation", "title": "Exact check of n!+1 for 2001 <= n <= 5000", "rests_on_open": false, "verdict": "pass", "reason": "The program exactly tests all 3000 values n = 2001..5000 with correct bounds and an exact integer square test, and an independent exact recomputation plus quadratic-non-residue witnesses for every n confirm that no n!+1 in the range is a square.", "usd": 0.5279, "seconds": 39, "error": ""}
---
# Referee report: `blueprint/tail-2001-5000-computation.md`

## The statement in my words

For each of the 3000 integers n with 2001 ≤ n ≤ 5000, n! + 1 is not a perfect square. It is declared as `kind: computation`, with check `python3 code/tail_2001_5000.py` and bounds exactly that range. It claims nothing for n ≥ 5001, and the notes say so explicitly.

## Attempts to break it

1. **Ran the project's program.** `python3 code/tail_2001_5000.py` printed `n in [2001, 5000] with n!+1 a perfect square: []` and the final `assert hits == []` did not fire.
2. **Independent exact recomputation.** I started from `math.factorial(2000)` rather than the program's own loop, multiplied up to n = 5000, and tested `isqrt(n!+1)^2 == n!+1` for each n. All 3000 values were checked, there were 0 squares, and the final product equals `math.factorial(5000)`.
3. **Independent modular certificate, not using `isqrt` or big integers.** For each n in the range I looked for a prime p in (5000, 7000) with n! + 1 a quadratic non-residue mod p, by Euler's criterion. A non-residue mod p cannot be an integer square. Every one of the 3000 values of n has such a witness, and it is always among the first 13 primes above 5000. This proves the statement by a route disjoint from the program's.
4. **Sanity of the square test.** The same `isqrt` test applied to n = 1..29 returns exactly {4, 5, 7}, so the test does detect squares and is not vacuously negative.

## Reading the proof (the program) step by step

- **Initial factorial.** `fact = 1; for k in range(2, LOW): fact *= k` runs k = 2..2000, so `fact` = 2000! on loop entry. This is correct and is computed from scratch; the note's "built from (2000)!" does not import any value from [[small-cases-computation]], so there is no real dependence on that statement.
- **Main loop.** `for n in range(LOW, HIGH + 1)` covers n = 2001..5000 inclusive at both ends. `fact *= n` comes before the test, so `fact` = n! when tested. There is no off-by-one.
- **Square test.** `root = math.isqrt(fact + 1)` is the exact floor square root on arbitrary-precision integers, with no floating point. An integer m is a square iff `isqrt(m)**2 == m`. This is correct.
- **Failure handling.** Hits are collected and `assert hits == []` fails loudly. A silent pass is not possible unless Python runs with `-O`, which the stated check command does not use; and the list is printed regardless.
- **Scope.** The statement quantifies over exactly the enumerated set; the front-matter bounds, the program's constants (LOW = 2001, HIGH = 5000) and the sentence all agree. Nothing is extrapolated.
- **Lean.** The statement does not rest on Lean, and there is no `lean/` directory in the folder. Nothing was needed from it.

## Remarks (not gaps)

- The note's phrase "the value already covered by [[small-cases-computation]]" is loose: that statement covers the non-squareness question for n ≤ 2000, not the value of 2000!. This is harmless, since the program recomputes 2000! itself.
- The statement's trust base is CPython's big-integer arithmetic and `math.isqrt`. My modular check (item 3) removes the dependence on `isqrt` and on multi-thousand-digit arithmetic.
- The notes correctly say this is a finite computation that leaves [[tail-beyond-2000]] open; no stronger claim is made.

## Finding

Every step holds. The program enumerates exactly the stated range with an exact test, and two independent recomputations agree with it, one of them by a different method.

REASON: The program exactly tests all 3000 values n = 2001..5000 with correct bounds and an exact integer square test, and an independent exact recomputation plus quadratic-non-residue witnesses for every n confirm that no n!+1 in the range is a square.
VERDICT: pass
