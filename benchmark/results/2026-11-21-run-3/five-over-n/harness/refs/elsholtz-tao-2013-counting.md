# Elsholtz-Tao 2013 - polynomially solvable classes and the square obstruction, for m = 4 only

**Citation.** Christian Elsholtz and Terence Tao, "Counting the number of solutions to the Erdős-Straus
equation on unit fractions", J. Aust. Math. Soc. 94 (2013), 50-105. Read: arXiv:1107.1010v6 (2 Aug 2015,
which corrects the statement of Proposition 1.9).

**Link.** https://arxiv.org/abs/1107.1010

**Files.** `refs/dl/misc/elsholtz-tao-1107.1010.pdf` and `refs/dl/misc/elsholtz-tao-1107.1010.txt`
(`pdftotext -layout`).

**How much was read.** Section 1 only (statements; no proofs).

## Statements (exact, from the .txt; all for the equation 4/n = 1/x + 1/y + 1/z)

> **Proposition 1.6 (Vanishing).** For any odd perfect square n, we have f_I(n) = f_II(n) = 0.

> This observation essentially dates back to Schinzel (see [25], [44], [68]) and Yamomoto (see [88]) and is
> an easy application of quadratic reciprocity [...] it does indicate a key difficulty in attacking this
> conjecture, in that when showing that f_I(p) or f_II(p) is non-zero, one can only use methods that must
> necessarily fail when p is replaced by an odd square such as p^2, which already rules out many strategies
> (e.g. a finite set of covering congruence strategies, or the circle method).

> It is well-known (see [49, 44]) that any primitive residue class n = r mod 840 is solvable by polynomials
> unless r is a perfect square. On the other hand, it is also known (see [44], [68]) that a primitive
> congruence class n = r mod q which is a perfect square, cannot be solved by polynomials (this also follows
> from Proposition 1.6).

Proposition 1.9 (Solvable congruences) lists four Type I families and three Type II families of classes
solvable by polynomials, e.g. "{n = −f mod 4ad}, where a, d, f ∈ N are such that f | 4a^2 d + 1" and
"−e mod 4ab, where a, b, e ∈ N are such that e | a + b and (e, 4ab) = 1".

> **Remark 1.10.** The results in this paper would also extend (with minor changes) to the more general
> situation in which the numerator 4 in (1.3) is replaced by some other fixed positive integer, a situation
> considered first by Sierpiński and Schinzel (see e.g. [74, 82, 51, 52, 77]).

([68] Schinzel 2000; [51], [52] Palamà 1958, 1959; [74] Sierpiński 1956; [77] Stewart 1964; [82] Vaughan
1970; [44] Mordell, Diophantine Equations, 1969.)

## What it means for the problem

Nothing here is stated for m = 5: the square obstruction (Proposition 1.6) and the classification
(Proposition 1.9) are proved for numerator 4, and Remark 1.10 only asserts that the paper's results "would
also extend". Pomerance-Weingartner (refs/pomerance-weingartner-2026-exceptions.md) use "the seven
congruences in [3, Proposition 1.9], with 4 replaced by m" as their sieve for m = 5.
