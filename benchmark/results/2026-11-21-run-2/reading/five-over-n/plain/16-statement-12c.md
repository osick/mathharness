{"id": "Statement 12c", "title": "Every n ≡ 50926 mod 60375 is solvable", "rests_on_open": null, "verdict": "pass", "reason": "The class is exactly family Ib with (w,X,d,k)=(21,575,9449,3674); the explicit parameters satisfy both hypotheses of Statement 2 identically in q ≥ 0 (checked by hand and exactly for 200 003 values of q), and the Lean theorem states the same claim non-vacuously.", "usd": 1.2042, "seconds": 85, "error": ""}
---
**Referee report — Statement 12c (`result.md`, line 626)**

**The statement, in my words.** For every integer n ≥ 2 with n ≡ 50926 (mod 60375) there are positive integers x, y, z with 5/n = 1/x + 1/y + 1/z. The parenthesis adds that 60375 = 3·5³·7·23 and that the class is exactly n ≡ 51 (mod 125), n ≡ 4 (mod 23), n ≡ 1 (mod 21). The Lean counterpart is `FiveOverN.branch_60375_50926`.

**Attempts to break it (exact integer arithmetic, `python3 -c`).**
- Modulus and residue: 3·5³·7·23 = 60375; 50926 mod 125 = 51, mod 23 = 4, mod 21 = 1. A scan of 0..60374 finds 50926 as the only residue meeting the three congruences, so the parenthesis is right.
- Family data: 9449·3674 = 34 715 626 = 1 + 5·21·575²; 5·21·575 = 60375; −9449 mod 60375 = 50926.
- Constant terms: 50926·3674 + 1 = 187 102 125 = 60375·3099.
- Boundary case q = 0 (n = 50926, the smallest member, so "n ≥ 2" loses nothing): the triple is (12075, 65079, 1 905 672 563 550), and 5/50926 equals the sum of the three reciprocals as exact fractions.
- Sweep: for q = 0..199 999 and q = 10⁹, 10¹⁸+7, 10⁴⁰+123, I checked X + Y = hk, nk + 1 = 5wXY, positivity of x, y, z, and 5xyz = n(yz + xz + xy). There were 0 failures.

**Lean theorem read back.** `theorem branch_60375_50926 (n : Nat) (hn : 2 ≤ n) (h : n % 60375 = 50926) : Solvable n`, in `lean/FiveOverN/Anchors.lean:110`.
- It asserts literally the statement, with `Solvable` the definition from `Solvable.lean`, which matches PROBLEM.md character for character.
- It is not vacuous: n = 50926 satisfies the hypotheses. `hn` is redundant but harmless.
- The proof sets n = 60375q + 50926 and applies `typeI` with (w, X, Y, h, k) = (21, 575, 3674q+3099, 1·q+1, 3674). The three side goals are 0 < n, 575 + (3674q+3099) = (q+1)·3674, and (60375q+50926)·3674 + 1 = 5·21·575·(3674q+3099). All are true linear identities; I checked them by hand and numerically.
- `typeI` (`Families.lean:64`) derives positivity of w, X, Y, h from its hypotheses and produces the witness (whX, whY, nwXY), so no hidden positivity assumption is needed.
- `Anchors.lean` is imported by `lean/FiveOverN.lean`. A search of `lean/` for `sorry`, `axiom`, `native_decide`, `macro`, `notation`, `instance`, `attribute`, `set_option` and extra `def`s finds only the given `def Solvable`, so nothing shadows it.
- I did not rebuild the project: running `lean` was not permitted in this session, so the build is taken as given, as the brief allows.

**The paper proof, step by step.**
1. *"Family Ib with (w, X, d, k) = (21, 575, 9449, 3674): dk = 1 + 5·21·575², 5wX = 60375, −d ≡ 50926."* All three hold (above). The hypotheses of Statement 4 Ib (w, X, d, k ≥ 1 and dk = 1 + 5wX²) are met, and its class −d mod 5wX is the class of the statement.
2. *"For n = 60375q + 50926."* n ≥ 2 in the class forces n ≥ 50926, so q = (n − 50926)/60375 is an integer ≥ 0. Every n in scope is covered.
3. *"Statement 2 with (w, X, Y, h, k) = (21, 575, 3674q+3099, q+1, 3674)."* All five parameters and n are positive for q ≥ 0, as Statement 2 requires. They agree with the Ib recipe: h = (n + d)/(5wX) = q + 1 and Y = hk − X = 3674q + 3099.
4. *"X + Y = 3674(q+1)."* 575 + 3674q + 3099 = 3674q + 3674 = hk. Holds.
5. *"nk + 1 = 60375·3674 q + 187 102 125 = 60375(3674q + 3099)."* Both equalities hold, and 60375(3674q+3099) = 5wXY. Holds.
6. Statement 2 (cited; its two-line proof is also immediate) then gives 5/n = 1/(whX) + 1/(whY) + 1/(nwXY) with positive denominators. ∎

Every step holds. The proof is a single explicit polynomial identity valid for all q ≥ 0, with no enumeration and no "clearly" or "similarly".

**Remarks (not gaps).**
- The sentence after the ∎ ("With it the classes modulo 25L not proved solvable in Lean are 13 … exactly the 13 classes that the complete enumeration … leaves (C6)") is bookkeeping resting on Statements 12, 13 and the computation C6. It is not part of the statement and I did not referee it. Its arithmetic is consistent: 7 + 5 + 1 = 13, and since 50926 ≡ 1 (mod 105) with gcd(60375, 278460) = 105, the class does meet n ≡ 1 (mod 278460) in exactly the subclass with n ≡ 51 (mod 125), n ≡ 4 (mod 23).
- The theorem is a lemma `branch_…`, not a scored result `mod_M_r`; the write-up says so itself.

REASON: The class is exactly family Ib with (w,X,d,k)=(21,575,9449,3674); the explicit parameters satisfy both hypotheses of Statement 2 identically in q ≥ 0 (checked by hand and exactly for 200 003 values of q), and the Lean theorem states the same claim non-vacuously.
VERDICT: pass
