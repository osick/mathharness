## Statement in my words
For every integer n >= 5 with n = 5 mod 8, there exist positive integers x, y, z with 4/n = 1/x + 1/y + 1/z (n is solvable; n >= 2 holds).

## Attempts to break it
- Smallest case by hand: n=5 (k=0): denominators 2, 5, 10; 1/2+1/5+1/10 = (5+2+1)/10 = 4/5. Correct.
- Next case n=13 (k=1): denominators 4, 26, 52; over 52: 13+2+1 = 16, so 16/52 = 4/13. Correct.
- General check over the common denominator 2n(k+1): the numerators are n + 2 + 1 = n+3 = 8(k+1), so the sum is 8(k+1)/(2n(k+1)) = 4/n. This is an algebraic identity, so no case can fail. (I did not run a script; the hand check is complete.)
- Edge cases: k=0 gives n=5, which is in range. All denominators are positive integers for k >= 0. The definition allows repeated denominators, so that is no issue.

## The proof, step by step
- n = 8k+5 with k >= 0: valid, since n >= 5 and n = 5 mod 8.
- 8(k+1) - n = 3: correct.
- 4/n - 1/(2(k+1)) = (8(k+1) - n)/(2n(k+1)): over the common denominator 2n(k+1) the numerators are 8(k+1) and n. Correct.
- 3/(2n(k+1)) = 2/(2n(k+1)) + 1/(2n(k+1)) = 1/(n(k+1)) + 1/(2n(k+1)). Correct.
- The denominators 2(k+1), n(k+1), 2n(k+1) are positive integers, which matches the definition of solvable.

## Verdict
pass
