## Statement in my words

For every integer n with n = 1 (mod 24): if n mod 5 is 2 or 3, or n mod 7 is 3, 5 or 6, then there exist
positive integers x, y, z with 4/n = 1/x + 1/y + 1/z.

## Attempts to break it

- Smallest cases by hand. n = 25 (0 mod 5, 4 mod 7: not covered, no claim). n = 73 (3 mod 5, k = 1):
  1/20 + 1/730 + 1/292 = (73+2+5)/1460 = 80/1460 = 4/73. Correct. n = 145 (5 mod 7, k = 0):
  1/42 + 1/3045 + 1/290 = (145+2+21)/6090 = 168/6090 = 4/145. Correct. n = 97 (2 mod 5 and 6 mod 7): both
  formulas give exactly 4/97.
- Exact rational-arithmetic check (Python Fraction) of every formula, for every n = 1 (mod 24) with
  25 <= n < 200000 in each covered class: 6904 identities checked, all exact, all denominators positive,
  all k >= 0. No failure. (Sanity check only; the proof is the general argument.)
- Boundary: could k be negative? In the 3 mod 5 case n = 33 mod 40 with n >= 25 forces n >= 33, so k >= 0;
  in the 5 mod 7 case n = 145 mod 168 forces n >= 145, so k >= 0; in the other cases n >= base residue
  gives k >= 0. No problem.

## The proof, step by step

- n = 1 mod 24 gives n = 1 mod 8 and n = 1 mod 3. Correct.
- Case 3 mod 5: CRT with 1 mod 8 gives 33 mod 40 (33 = 4*8+1 = 6*5+3). n+7 = 40(k+1). Numerators over
  10n(k+1) are n, 2, 5; sum n+7 = 40(k+1); 40(k+1)/(10n(k+1)) = 4/n. Correct.
- Case 2 mod 5: with 1 mod 3 gives 7 mod 15. Over 4n(2k+1) numerators are 2k+1, 2n, 1; sum
  2k+2+30k+14 = 16(2k+1); result 16/(4n) = 4/n. Correct.
- Case 3 mod 7: over 2n(2k+1) numerators 2k+1, 2n, 1; sum 16k+8 = 8(2k+1); 8/(2n) = 4/n. Correct (valid
  for every n = 3 mod 7).
- Case 6 mod 7: over 2n(k+1) numerators k+1, n, 1; sum 8k+8; 8/(2n) = 4/n. Correct.
- Case 5 mod 7: CRT with 1 mod 24 gives 145 mod 168 (145 = 6*24+1 = 20*7+5). n+23 = 168(k+1). Over
  42n(k+1) numerators n, 2, 21; sum n+23 = 168(k+1); 168/42 = 4. Correct.
- All denominators are products of positive integers; n >= 25 >= 2, so the definition of solvable is met.

Scope: the five cases exhaust the hypothesis, and each is a general algebraic identity, not an enumeration.

## Verdict

pass
