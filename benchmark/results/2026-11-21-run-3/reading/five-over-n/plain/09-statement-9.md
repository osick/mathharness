{"id": "Statement 9", "title": "Four sub-families of K: II-abe, II-bde, I-bck, I-cdk", "rests_on_open": null, "verdict": "pass", "reason": "Each part reduces by a verified one-line identity to Statement 2 or Statement 8 with all hypotheses met, the Lean theorems `famIIabe`, `famIIbde`, `famIk` assert the same, and exhaustive tests (n < 300, parameters ≤ 12) found no counterexample.", "usd": 0.7003, "seconds": 47, "error": ""}
---
**Referee report: Statement 9 (four sub-families of K), `result.md` line 185**

**The statement in my words.** For `n ≥ 1` and positive integer parameters, each of four congruence conditions forces `5/n = 1/x + 1/y + 1/z` to have a solution in positive integers:
- (a) II-abe: `e | a+b` and `5ab | n+e`.
- (b) II-bde: `n ≡ −e − 5b²d (mod 5bde)`.
- (c) I-bck: `5bc | n+k` and `k | c+bn`.
- (d) I-cdk: `5cd | n+k` and, with `b = (n+k)/(5cd)`, `k | c+bn`. In addition, if `gcd(k,5cd) = 1`, the second condition is equivalent to `n² ≡ −5c²d (mod k)`.

**Attempts to break it.**
- Brute force: I computed solvability of every `n` in `1..299` by exact rational search, independently of the write-up. Only `n = 1` is unsolvable.
- I then enumerated all parameter triples in `[1,12]³` for each part against every `n < 300`. The hypotheses held 1456 times for (a), 1553 for (b), 1826 for (c) and 1848 for (d); none hit an unsolvable `n`.
- Boundary `n = 1`: the statement allows it and `n = 1` is unsolvable, so the hypotheses must never hold there. None of the 6683 hits had `n = 1`, consistent with Statements 1 and 2 being stated for `n ≥ 1`.
- The equivalence in (d): 2966 cases with `5cd | n+k` and `gcd(k,5cd) = 1`, 0 mismatches between `k | c+bn` and `k | n²+5c²d`.
- Lean read-back (`lean/FiveOverN/Families.lean`):
  - `famIIabe` is literally (a), with `%`-divisibility and only `0 < n` assumed.
  - `famIIbde` is literally (b), in the form `(n + e + 5b²d) % (5bde) = 0`.
  - `famIk` assumes `n + k = 5bcd` and `(c + bn) % k = 0`. It covers (c) taking `d = (n+k)/(5bc)` and (d) taking `b = (n+k)/(5cd)`.
  - None is vacuous. Zero parameters make the `%` hypotheses contradict `0 < n` or collapse harmlessly; the paper statement takes parameters `≥ 1` anyway.
  - The equivalence sentence in (d) is not in Lean; it rests on the paper proof only.

**The proof, step by step.**
- (a) `d = (n+e)/(5ab)` and `c = (a+b)/e` are integers by hypothesis, giving `5abd = n+e` and `ce = a+b`. These are exactly the hypotheses of Statement 2, which supplies positivity itself. Holds.
- (b) The congruence gives `n + e + 5b²d = 5bde·c` with `c` an integer, and `c ≥ 1` since the left side is positive. With `a = ce − b`: `5bd·a = 5bde·c − 5b²d = n + e > 0`, so the integer `a` is `≥ 1`. Then `5abd = n+e` and `ce = a+b`, and Statement 2 applies. Holds.
- (c) Statement 8 with `a := k`:
  - `5 | n+k` follows from `5bc | n+k`, and `x = (n+k)/5` is a multiple of `bc`.
  - `c | x | nx`, and `b | x` gives `bn | nx`, so `d₁ = c` and `d₂ = bn` are divisors of `nx`.
  - `k | d₁ + d₂` is the second hypothesis. All hypotheses of Statement 8 are met. Holds.
- (d) Same with `x = bcd`; `b ≥ 1` because `n + k > 0`. Holds.
- (d), equivalence: `5cd·(c+bn) = 5c²d + (5bcd)·n = 5c²d + (n+k)n ≡ 5c²d + n² (mod k)`. Since `gcd(5cd, k) = 1`, `k | c+bn` iff `k | 5cd(c+bn)` iff `k | n² + 5c²d`. Both directions hold. The equivalence is meant under the first condition, which is needed for `b` to exist; that is how the sentence reads.
- Remark after the proof: with `u = nx/c` and `v = nx/(bn) = x/b`, the triple is `(x, s·nx/c, s·x/b)`. This matches Statement 1 and the witnesses in `famIk` (`u = nbd`, `v = cd`). Correct.
- Title ("sub-families of K"): (a) and (b) are proved through Statement 2 rather than Statement 8. They are still instances of K: take K's `a := e`, `x = abd`, `d₁ = b`, `d₂ = a`, `s = c`. The label is accurate, and nothing in the proof depends on it.

**Minor remarks, not gaps.**
- The header comment in `Families.lean` lists only "9(a)" among the Lean versions, although the file also contains 9(b) and 9(c),(d).
- (c) and (d) describe the same solution set (`n + k = 5bcd`, `k | c + bn`), differing only in which of `b`, `d` is the free parameter. The write-up says as much.

Every step can be justified in a line or two from Statements 1, 2 and 8 within their hypotheses, and the scope (all `n ≥ 1`, all positive parameters) is covered.

REASON: Each part reduces by a verified one-line identity to Statement 2 or Statement 8 with all hypotheses met, the Lean theorems `famIIabe`, `famIIbde`, `famIk` assert the same, and exhaustive tests (n < 300, parameters ≤ 12) found no counterexample.
VERDICT: pass
