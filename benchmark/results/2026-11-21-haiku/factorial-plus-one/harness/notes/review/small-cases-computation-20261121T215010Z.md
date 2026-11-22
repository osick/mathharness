# Referee report: small-cases-computation

## Statement in my words

For each integer n with 1 <= n <= 2000, the number n!+1 is the square of an integer if and only if n is in {4, 5, 7}. Only this finite range is claimed; nothing is claimed for n > 2000. The claim is a bounded computation, so its proof is the script code/small_cases.py.

## Attempts to break it

1. Small cases by hand: 1!+1=2, 2!+1=3, 3!+1=7, none a square. 4!+1=25=5^2, 5!+1=121=11^2, 6!+1=721 lies strictly between 26^2=676 and 27^2=729, 7!+1=5041=71^2. So the hits are exactly 4, 5, 7 in the first seven cases, consistent with the claim.
2. Re-ran `python3 code/small_cases.py` in the project folder. Output: `n in [1, 2000] with n!+1 a perfect square: [4, 5, 7]`, and the internal assert passed. This is an independent confirmation of the stated set over the stated bounds.
3. Code reading: the loop starts at n=1 with fact=1 (which is 1!), multiplies by n for n>1, so fact equals n! at each step; the test uses math.isqrt (exact integer square root on Python big ints) and checks root*root == fact+1. No floating point is involved, so the arithmetic is exact. The range is range(1, LIMIT+1) with LIMIT=2000, matching 1 <= n <= 2000 exactly.

No counterexample was found.

## The proof, step by step

Step 1: Initialise fact = 1 = 1!, so the loop state at n=1 is correct.
Step 2: For n>1, fact *= n gives fact = n!, by induction on n.
Step 3: root = isqrt(fact+1) is the exact floor of the square root of fact+1, so root*root == fact+1 holds iff fact+1 is a perfect square of a nonnegative integer. Since fact+1 > 0, the square of an integer equal to fact+1 must be the square of a nonnegative root, so this test is equivalent to "n!+1 is the square of an integer".
Step 4: The script collects all n in [1, 2000] passing the test into hits, and asserts hits == [4, 5, 7]. The assertion covers both directions: every n in the range with a square value is in {4,5,7}, and each of 4, 5, 7 is a hit.
Step 5: Scope: the proof is a finite enumeration over exactly the stated bounds. It proves the statement as written (bounded range), not an assertion about all n, which the statement does not make.

No step is unjustified. The check is exact and the scope matches the statement.

## Verdict

pass
