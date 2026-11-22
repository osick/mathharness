## Statement in my words

Assuming the ABC conjecture, the set N of positive integers n such that n!+1 is the square of an integer is finite. Quantifiers: the ABC hypothesis is global; the conclusion is finiteness of N only, with no bound on its size given.

## Attempts to break it

- Small cases: n=1 gives 2, n=2 gives 3, n=3 gives 7 (none square); n=4 gives 25 = 5^2, so 4 is in N. N is nonempty but consistent with finiteness; the known solutions (4, 5, 7) are finitely many, matching the claim. No counterexample to finiteness appears in the small range.
- Reduction check: the map n -> x (non-negative root of n!+1) is well defined and x >= 2 since n!+1 >= 2. Then (x, n) solves x^2 - 1 = n! in positive integers. Injectivity holds because the second coordinate is n. Both steps are correct.
- Hypothesis check: the cited lemma abc-finiteness-luca assumes ABC and concludes finiteness of positive-integer solutions (x, n) of x^2 - 1 = n!. This matches the hypothesis and scope of the theorem. The reduction step is a valid injection from N into a finite set, so N is finite.

I did not verify the cited paper's text (Luca 2002); I take the cited statement as given, as the packet directs.

## The proof, step by step

1. Let n in N and x an integer with n!+1 = x^2. Replacing x by |x| gives x >= 0; n!+1 >= 2 forces x >= 2. Then x^2 - 1 = n!, so (x, n) is a positive-integer solution. Justified.
2. phi(n) = (x, n), with x the unique non-negative square root of n!+1 (unique since t -> t^2 is injective on non-negative integers). Well defined. Justified.
3. phi is injective since its second coordinate is n. Justified.
4. By abc-finiteness-luca, under ABC the solution set of x^2 - 1 = n! in positive integers is finite. Its hypothesis (ABC) is the standing hypothesis of the theorem, and the conclusion is used exactly as stated. Justified.
5. phi(N) is a subset of a finite set, so finite; N is in bijection with phi(N), so N is finite. Justified.

The proof is a short reduction. All its content rests on the cited lemma, which is stated with the same hypothesis and scope. Scope: the proof proves the statement as written (finiteness of N for all n), not a special case.

## Verdict

pass. Each step is justified from the stated hypotheses and the cited lemma used with its exact hypothesis (ABC). The reduction and injectivity are correct. The only dependence is on the cited Luca result, which I accept as stated.
