# Review of abc-finiteness-luca (cited, comparison with Luca 2002, Proposition 1)

## Statement in my words

Assuming the full ABC-conjecture, the equation x^2 - 1 = n! has only finitely many solutions (x, n) in positive integers. The hypothesis is the full ABC-conjecture, with no weakened form. The conclusion is finiteness of the solution set. Nothing else is claimed.

## Attempts to break it

- Specialisation check: the source's Proposition 1 is for any P with integer coefficients and degree d >= 2, with conclusion "only finitely many solutions (x, n)". Taking P(X) = X^2 - 1 (integer coefficients, degree 2) gives exactly the cited statement. No hypothesis is dropped and nothing is strengthened.
- Hypothesis form: the source hypothesis is "The ABC-conjecture", stated unconditionally as the full conjecture. The statement's "Assume the ABC-conjecture" matches it. The weak form (Luca's equation (3)) is used only for Overholt's result, not here, so there is no mismatch of hypothesis strength.
- Equation check: the source notes equation (2) of the paper is x^2 - 1 = n!, which is the Brocard-Ramanujan equation, and that is the equation of the statement.
- Degenerate cases: n = 1 and n = 2 give n! = 1 and 2, and x^2 = 2 or 3 has no integer solution, so there is no conflict with finiteness. Nothing in the statement is contradicted by small cases.
- Scope: the statement is a conditional finiteness claim, not a claim about all n, and no computation is offered as proof.
- Citation place: the source copy is refs/luca-2002-overholt.md, which records Proposition 1 on p. 270. I did not read pp. 271-273 (proof), but the statement does not depend on the proof.

## The proof, step by step

The statement is a cited result, so the review is a comparison with the source, not a proof check. The packet's statement has no proof of its own to check. The only step is the specialisation P(X) = X^2 - 1 in Proposition 1, which is valid because X^2 - 1 has integer coefficients and degree 2 >= 2. Proposition 1 gives finiteness of solutions (x, n) of P(x) = n!, which is x^2 - 1 = n!. The restriction to positive integers is implied by the source's own convention n > 0 and the same positivity used in the statement.

## The source says

From the source copy, Proposition 1 (p. 270):

> The ABC-conjecture implies that equation (1) has only finitely many solutions (x, n).

Equation (1) is P(x) = n! with P of degree >= 2 (abstract, p. 269):

> In this note, we show that the ABC-conjecture implies that a diophantine equation of the form P(x) = n! with P with integer coefficients and degree d >= 2 has only finitely many integer solutions (x, n) with n > 0.

Equation (2) of the paper is the Brocard-Ramanujan equation (intro, p. 269):

> Recent computations by Berndt and Galway (see [2]) showed that the largest value of n in the range n < 10^9 for which equation (2) has a positive integer solution x is n = 7.

## Verdict

pass - the statement is exactly Luca's Proposition 1 specialised to P(X) = X^2 - 1 (integer coefficients, degree 2), with the same full ABC hypothesis and the same finiteness conclusion; no hypothesis is dropped or strengthened.
