# Referee report: `outside-residual` (theorem)

Reviewed blind, from the packet only. I read the statement, its proof, and the statements of the seven
items it may use (`solvable`, `classes-mod-5`, `small-prime-multiples`, `layer-36`, `layer-7`, `layer-13`,
`layer-17`) as they stand in `blueprint/`. I did not read their proofs or plans beyond the statement line,
nor `notes/` (other than my own scratch files below), `journal/`, the git history or any earlier review.

Scratch files (mine): `notes/review/outside_residual_cases.py`, `notes/review/outside_residual_search.py`.

## Statement in my words

For every integer n with n >= 2: if 278460 does not divide n - 1, then there are positive integers
x, y, z (repetitions allowed) with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

The statement also asserts the factorisation 278460 = 2^2 * 3^2 * 5 * 7 * 13 * 17. That is correct:
4 * 9 = 36, 36 * 5 = 180, 180 * 7 = 1260, 1260 * 13 = 16380, 16380 * 17 = 278460.

Hypotheses: n integer, n >= 2, n not congruent to 1 modulo 278460. No other hypothesis. The quantifier is
over all such n (not only primes, not only n coprime to 278460). Nothing is claimed about the class
n = 1 mod 278460. The statement has no `lean:` field: it is a prose theorem, there is no Lean statement to
read back, and it is not itself of the scored form `mod_M_r` (it is a union of 278459 classes).

The proof is a reduction: it derives the theorem from six other blueprint statements. Five of them are
marked "open, not solid yet" and one "claimed, not solid yet". So what is under review is the implication
"the six statements, as stated => the theorem". Whether those six are proved is tracked elsewhere and is
not judged here.

## Attempts to break it

1. **Brute-force search for an unsolvable n, independent of every identity in the project.**
   For n and x with a = 5x - n > 0, b = nx: 5/n - 1/x = a/b, and a/b = 1/y + 1/z iff
   (ay - b)(az - b) = b^2. The script `outside_residual_search.py` runs x over n/5 < x <= 3n/5 and
   looks for a divisor d of b^2 with a | b + d and a | b + b^2/d; each hit is re-verified in exact
   integers against 5xyz = n(yz + xz + xy) with x, y, z > 0.
   - `outside_residual_search.py 2 278462`: all 278460 values n = 2, ..., 278462 other than 278461 were
     tested; this is one representative (the least one >= 2) of **every** residue class modulo 278460
     other than the class of 1. Output: `tested 278460, excluded (n = 1 mod 278460): [278461]`,
     `counterexamples: []`. Largest 5x - n needed: 29 (at n = 109621).
   - Outcome: no counterexample.

2. **Targeted attack on the thinnest part: n = 1 mod 1260 (cases 5 and 6 of the proof), larger n.**
   `outside_residual_search.py 1261 30000000 1260`: all n = 1 mod 1260 with 1261 <= n <= 3 * 10^7 and
   n not = 1 mod 278460 (23702 values; the 107 values n = 1 mod 278460 in the range were skipped, as the
   statement excludes them). Output: `counterexamples: []`, largest 5x - n needed 39 (n = 1953001).
   - Outcome: no counterexample.

3. **Attack on the logic of the reduction: is there an n outside 1 mod 278460 that falls through the
   case split, or lands in a case whose invoked statement does not literally apply?**
   `outside_residual_cases.py` encodes the hypotheses of the six statements exactly as written
   (including gcd(n, 6) = 1 for `layer-36`, "n = 1 mod 10" for `layer-7`, "n = 1 mod 210" for
   `layer-13`/`layer-17`, "not 0, 1" modulo 7, 13, 17) and the proof's case order, and evaluates them on
   n itself for n = 2, ..., 835381 (three full periods of 278460). It asserts, for every n: the
   intermediate claims of the proof (n = 1 mod 180, 10, 30 after case 3; n = 1 mod 210, 1260 after
   case 4); that the statement invoked in n's case has its hypotheses satisfied; that case 7 is exactly
   n = 1 mod 278460. All assertions hold. Since every modulus used (2, 3, 5, 6, 7, 10, 13, 17, 30, 36,
   180, 210, 1260) divides 278460 (asserted in the script), every predicate depends only on
   n mod 278460, so three periods is a complete check of the case logic for all n >= 2.
   Residues per case modulo 278460: case 1: 222768, case 2: 41868, case 3: 12672, case 4: 960,
   case 5: 176, case 6: 15, case 7: 1 (the residue 1); sum 278460. Cross-check by hand: residues
   = 1 mod 5 coprime to 2 * 3 * 7 * 13 * 17 number 6 * 1 * 6 * 12 * 16 * 2 = 13824
   = 12672 + 960 + 176 + 15 + 1. Correct.
   - Outcome: no n falls through; no case misuses a statement.

4. **Smallest member of each case and the boundary, by hand / explicit triple.**
   - n = 2 (case 1): (1, 1, 2); 5 * 2 = 10 = 2 * (2 + 2 + 1).
   - n = 6 (case 2; 6 = 1 mod 5, even): (2, 4, 12); 1/2 + 1/4 + 1/12 = 10/12 = 5/6.
   - n = 11 (case 3; 11 mod 36 = 11, gcd(11, 6) = 1): (3, 11, 33); 1/3 + 1/11 + 1/33 = 15/33 = 5/11.
   - n = 181 (case 4; 181 = 1 mod 180, 181 mod 7 = 6): (39, 543, 7059); 13 * 543 = 7059 = 39 * 181,
     so the sum is (181 + 13 + 1)/7059 = 195/7059 = 5/181.
   - n = 2521 (case 5; = 1 mod 1260, mod 13 = 12, mod 17 = 5): (506, 141790, 373700435), verified
     with exact fractions.
   - n = 16381 (case 6; = 1 mod 16380, mod 17 = 10): (3278, 5966378, 661934112031), verified with
     exact fractions.
   - Boundary: n = 278459, 278460, 278462 (neighbours of the excluded 278461) are all solvable
     (explicit triples found and verified); n = 278461 is excluded by hypothesis; n = 1 is excluded
     by n >= 2 (and is = 1 mod 278460 anyway); n = 0 is excluded by n >= 2.
   - Outcome: nothing breaks at the small or boundary cases.

5. **Degenerate reading of the hypotheses of the used statements.** Each used statement needs n >= 2;
   the theorem assumes n >= 2 throughout, so no case hands a statement an n it does not cover. No case
   uses a statement at n = 1 or n = 0. Cases 2 and 6 carry a hypothesis that the invoked statement does
   not need (n = 1 mod 5; n = 1 mod 13): harmless.
   - Outcome: nothing.

## The proof, step by step

Setup: n >= 2, 278460 does not divide n - 1.

- **Case 1** (n not = 1 mod 5): `classes-mod-5` states "every integer n >= 2 with n not = 1 mod 5 is
  solvable". Hypotheses are exactly those of the case. Justified.

- **Case 2** (n = 1 mod 5 and one of 2, 3, 7, 13, 17 divides n): `small-prime-multiples` states "every
  integer n >= 2 divisible by at least one of 2, 3, 7, 13, 17 is solvable". Applies. Justified.

- **"From now on n = 1 mod 5 and none of 2, 3, 7, 13, 17 divides n."** This is the negation of
  (case 1 or case 2): not(n not = 1 mod 5) and not(n = 1 mod 5 and some p | n). Justified.

- **Case 3** (n not = 1 mod 36): gcd(n, 6) is a divisor of 6, hence 1, 2, 3 or 6; each of 2, 3, 6 would
  give 2 | n or 3 | n; so gcd(n, 6) = 1. `layer-36` needs n >= 2, n = 1 mod 5, gcd(n, 6) = 1,
  n not = 1 mod 36: all present. Justified.

- **"From now on n = 1 mod 36; so n = 1 mod 180, in particular mod 10 and mod 30."** 5 | n - 1,
  36 | n - 1, gcd(5, 36) = 1, so 180 | n - 1; 10 | 180 and 30 | 180. Justified.

- **Case 4** (n not = 1 mod 7): 7 does not divide n, so n not = 0 mod 7. `layer-7` needs n >= 2,
  n = 1 mod 10, n not = 0, 1 mod 7: all present. Justified.

- **"From now on n = 1 mod 7; so n = 1 mod 210 and mod 1260."** 30 | n - 1 and 7 | n - 1 with
  gcd(30, 7) = 1 give 210 | n - 1; 180 | n - 1 and 7 | n - 1 with gcd(180, 7) = 1 give 1260 | n - 1.
  Justified.

- **Case 5** (n not = 1 mod 13): 13 does not divide n, so n not = 0 mod 13. `layer-13` needs n >= 2,
  n = 1 mod 210, n not = 0, 1 mod 13: all present. Justified.

- **Case 6** (n = 1 mod 13, n not = 1 mod 17): 17 does not divide n, so n not = 0 mod 17. `layer-17`
  needs n >= 2, n = 1 mod 210, n not = 0, 1 mod 17: all present. Justified.

- **Case 7** (n = 1 mod 13 and mod 17): 1260, 13, 17 divide n - 1. 13 and 17 are distinct primes and
  neither divides 1260 = 2^2 * 3^2 * 5 * 7, so the three are pairwise coprime and their product divides
  n - 1. 1260 * 13 * 17 = 16380 * 17 = 278460. So n = 1 mod 278460, against the hypothesis. Justified.

- **Exhaustiveness.** Cases 1, 2 and "neither"; within "neither", case 3 or n = 1 mod 36; within that,
  case 4 or n = 1 mod 7; within that, the three cases 5, 6, 7 partition by (n mod 13 = 1?, n mod 17 = 1?).
  Justified; also confirmed mechanically (attempt 3).

- **Only listed statements are used**, each within its hypotheses as stated. The Stewart (1964)
  attribution and the "35 classes suffice" remark sit in the Notes section and are not used by any
  step; I did not check the attribution against a source and it does not bear on the proof.
  (The count 4 + 5 + 11 + 15 = 35 and phi(278460) = 2 * 6 * 4 * 6 * 12 * 16 = 55296 are correct.)

- **Scope.** The proof handles every n >= 2 outside the class 1 mod 278460: it is an argument on
  congruence conditions, not an enumeration, and my computations are only attempts at refutation, not
  part of the justification. It proves the statement as written, given the six statements used.

Remarks (not gaps):

- The theorem is exactly as solid as its six inputs. At the time of this review `classes-mod-5` is
  "claimed" and `small-prime-multiples`, `layer-36`, `layer-7`, `layer-13`, `layer-17` are "open, not
  solid yet". This report certifies the reduction only.
- For the scored Lean results this statement does not by itself yield a theorem of the form `mod_M_r`;
  the classes have to be stated one by one (or per layer). That is outside this statement.

## Verdict

pass - I could not break the statement (no counterexample among one representative of every admissible residue class, nor in the class 1 mod 1260 up to 3 * 10^7), the case split is exhaustive and every case meets the hypotheses of the statement it invokes exactly as stated; the result is conditional on the six used statements, which are not yet solid and were not judged here.
