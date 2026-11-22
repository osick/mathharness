{"id": "Statement 2", "title": "Identity (B) gives a three-unit-fraction decomposition of 5/n", "rests_on_open": null, "verdict": "pass", "reason": "Putting the three fractions over nefwt gives (nt + e + nf)/(nefwt) = 5efwt/(nefwt) = 5/n under the stated hypothesis with all letters positive; every step checks and 3852 exhaustive plus 2201 random exact cases show no failure.", "usd": 1.0246, "seconds": 56, "error": ""}
---
# Referee report: Statement 2, Identity (B), `result.md` lines 88–96

## The statement in my words

For positive integers n, e, f, w, t with 5efwt = n(t + f) + e, the three positive integers x = efw, y = nfwt, z = ewt satisfy 5/n = 1/x + 1/y + 1/z. So n is solvable, with this explicit triple.

## Attempts to refute

- **Exhaustive small cases.** For all e, f, w, t in 1..13 I took every tuple where n = (5efwt − e)/(t + f) is a positive integer: 3852 tuples. For each I checked, in exact rational arithmetic, both 1/x + 1/y + 1/z = 5/n and the cleared form 5xyz = n(yz + xz + xy) with x, y, z > 0. There were 0 failures.
- **Larger letters.** 200 000 random tuples with e, f, t ≤ 300 and w ≤ 10⁶ gave 2201 that meet the hypothesis; all satisfy the identity exactly.
- **Boundary n = 1.** 5/1 has no decomposition, so the hypothesis must be unsatisfiable there. It is: 5efwt ≥ 5·max(e, f, t) > e + f + t. A search over letters in 1..29 confirms no tuple. The statement is vacuous at n = 1, not false.
- **Not vacuous in general.** e = f = w = t = 1 gives 5 = 2n + 1, so n = 2 and (x, y, z) = (1, 2, 1): 1 + 1/2 + 1 = 5/2. With letters up to 39 the values of n reached start 2, 3, 4, 6, 7, 8, …
- **Polynomial identity without the hypothesis.** By hand, 5xyz − n(yz + xz + xy) = n·e·f·w²·t·(5efwt − n(t + f) − e). I confirmed this on 100 000 random integer points up to 10⁹. The right side vanishes exactly under the hypothesis, so there is no hidden dependence on signs, coprimality or size.
- **Degenerate triples.** x, y, z may coincide (as in n = 2). Neither the statement nor `PROBLEM.md` asks for distinct denominators, so this is not a defect.

## The proof, step by step

The proof is one line: put the right side over the common denominator nefwt.

1. 1/(efw) = nt/(nefwt), since nefwt = (efw)·(nt).
2. 1/(nfwt) = e/(nefwt), since nefwt = (nfwt)·e.
3. 1/(ewt) = nf/(nefwt), since nefwt = (ewt)·(nf).
4. The sum is (nt + e + nf)/(nefwt), exactly as written in the proof.
5. nt + e + nf = n(t + f) + e = 5efwt by the hypothesis.
6. 5efwt/(nefwt) = 5/n; cancelling efwt is legitimate because e, f, w, t ≥ 1. All denominators are non-zero because every letter and n is positive.

Every step holds. The hypotheses used are exactly those stated: positivity of the five letters and the one equation. No other statement of the write-up is cited.

## The Lean reference (`solvable_B`, `lean/FiveOverN/Basic.lean`)

Read back literally: for natural numbers n, e, f, w, t, all > 0, with `5 * e * f * w * t = n * (t + f) + e`, it concludes `Solvable n`. That is the existence of some positive x, y, z with `5 * x * y * z = n * (y * z + x * z + x * y)`.

- The hypothesis is the same equation as in Statement 2, with no truncated subtraction or division, so there is no `Nat` artefact.
- It is not vacuous: n = 2, e = f = w = t = 1 satisfies it.
- Its conclusion is weaker than Statement 2: existence only, not the named triple. The witnesses in the proof term are `e*f*w`, `n*f*w*t`, `e*w*t`, the same triple.
- Statement 2 does not rest on Lean. The paper proof above is complete by itself; the Lean lemma is a consistent cross-check.

## Remarks (not gaps)

- The proof writes the numerator as "nt + e + nf" and the hypothesis as "n(t + f) + e"; the regrouping is left implicit and is trivial.
- I did not rebuild the Lean project; I took its build as given, as permitted.

REASON: Putting the three fractions over nefwt gives (nt + e + nf)/(nefwt) = 5efwt/(nefwt) = 5/n under the stated hypothesis with all letters positive; every step checks and 3852 exhaustive plus 2201 random exact cases show no failure.
VERDICT: pass
