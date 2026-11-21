# Graham 2013 (survey): Sierpiński's conjecture "verified for 5 ≤ n ≤ 1057438801"

**Citation.** R. L. Graham, *Paul Erdős and Egyptian fractions*. The file I read is the author's copy from
https://mathweb.ucsd.edu/~ronspubs/13_03_Egyptian.pdf, headed "BOLYAI SOCIETY MATHEMATICAL STUDIES, 2x ...
Erdős ... pp. 1-21." (The survey appeared in the Bolyai Society's Erdős centennial volume, 2013; I did not
take the volume number and pages from a source I read.)

**Read:** pp. 1-6 and 14-21 of the author's copy, 2026-11-21.

**Files.**
- `refs/src/graham-2013/graham-2013-paul-erdos-and-egyptian-fractions.pdf`
- This file is the text copy; passages typed from the pages.

## Passages (verbatim, p. 4)

> In particular, it follows from this that there are relatively few solutions to (2) for most n. However,
> Vaughan [58] has shown that the number of n ≤ x for which the Erdős-Straus conjectures fails is
> O(x exp(-c (log x)^{2/3})), c > 0. As of this writing, the original conjecture of Erdős and Straus is still
> unresolved.

> Motivated by the Erdős-Straus conjecture, Sierpiński [55] made the analogous conjecture for the fractions
> 5/n, namely, that for all n ≥ 5, there is a decomposition:
> 5/n = 1/x_1 + 1/x_2 + 1/x_3,  1 ≤ x_1 < x_2 < x_3.
> This has been verified for 5 ≤ n ≤ 1057438801 (see [39]). More generally, Schinzel (also in [55])
> conjectured that for any fraction a/n, one can express it as:
> a/n = 1/x_1 + 1/x_2 + 1/x_3,  1 ≤ x_1 < x_2 < x_3,
> provided n > n_0(a). Needless to say, these conjectures are currently still unsettled.

References (pp. 16): [39] R. K. Guy, Unsolved Problems in Number Theory, Third edition, Springer, New York,
2004, 437 pp. [55] W. Sierpiński, Sur les décompositions de nombres rationnels en fractions primaires,
Mathesis, 65 (1956), 16-32. [58] R. C. Vaughan, On a problem of Erdős, Straus and Schinzel, Mathematika. 17
(1970), 193-198.

## Note

Graham states the conjecture with DISTINCT denominators x_1 < x_2 < x_3 and for n ≥ 5; the project's `Solvable`
allows equal denominators and starts at n = 2. The survey gives the bound 1057438801 on Guy's authority and
does not mention the residue class 1 mod 278460.
