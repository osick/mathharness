# Schinzel 2000 - no polynomial identity m/(ax+b) = 1/F1 + 1/F2 + 1/F3 under two sets of hypotheses

**Citation.** A. Schinzel, "On sums of three unit fractions with polynomial denominators", Functiones et
Approximatio Commentarii Mathematici XXVIII (2000), 187-194. DOI 10.7169/facm/1538186694. Reprinted as paper
A15 in Andrzej Schinzel, Selecta, Vol. I (EMS, 2007), pp. 116-123 (reprint not read: subscription only).

**Link.** https://doi.org/10.7169/facm/1538186694 (Project Euclid; the site refused automated download).
The copy read is the Internet Archive capture of the publisher's PDF:
https://web.archive.org/web/20220527095518id_/https://projecteuclid.org/journals/functiones-et-approximatio-commentarii-mathematici/volume-28/issue-none/On-sums-of-three-unit-fractions-with-polynomial-denominators/10.7169/facm/1538186694.pdf

**Files.** `refs/dl/schinzel2000/schinzel2000.pdf` (8 pages, scan) and
`refs/dl/schinzel2000/schinzel2000.txt` (`pdftotext -layout`; the OCR drops symbols, e.g. it prints
"m = 0 mod 4" where the page has "m ≡ 0 mod 4"). The quotations below were transcribed from the page
images.

**How much was read.** The whole paper (statements and proofs), from the page images.

## Setting, p. 187 (exact)

> Sierpiński [10] has made an analogous conjecture concerning 5/n and the writer has conjectured that for
> every positive integer m the equation (1) m/n = 1/x1 + 1/x2 + 1/x3 is solvable in positive integers
> x1, x2, x3 for all integers n > n0(m) (see [10], p. 25). For m ≤ 12 one knows many identities
> (2) m/(ax + b) = 1/F1(x) + 1/F2(x) + 1/F3(x), where a, b are integers, a > 0 and F_i are polynomials with
> integral coefficients and the leading coefficients positive, see [1], [5], [7], [8], [11], Section 28.5.
> It could seem that a proof of solvability of (2) for a fixed m and n > n0(m) could be obtained by
> producing a finite set of identities of the form (2) with a fixed a and b running through the set of all
> residues mod a. The theorems given below show that this is impossible.

([1] Aigner 1964, [5] Kiss 1960, [7] Obláth 1950, [8] Palamà 1958, [11] Stewart, Theory of Numbers, 2nd ed.
1964.)

## The theorems, p. 188 (exact)

> **Theorem 1.** Let a, b be integers, a > 0, (a, b) = 1. If b is a quadratic residue mod a, then there
> are no polynomials F1, F2, F3 in Z[x] with the leading coefficients positive, satisfying (2) with
> m ≡ 0 mod 4.

> **Theorem 2.** Let m, a, b be integers, a > 0, m > 3b > 0. There are no polynomials F1, F2, F3 in Z[x]
> with the leading coefficients positive, satisfying (2).

Remarks following the theorems, p. 188 (exact):

> Theorem 1 in the crucial case m = 4 has been quoted in the book [4] (earlier inaccurately in [3]), but
> the proof has not been published before. The theorem is closely related to a result of Yamamoto [12] and
> the crucial lemma is a consequence of his work. Possibly, Theorem 2 can be generalized as follows. Let
> k, m, a, b be positive integers, m > kb. There are no polynomials F1, F2, ..., Fk in Z[x] with the leading
> coefficients positive such that m/(ax + b) = Σ_{i=1}^{k} 1/F_i(x).

([4] Guy, Unsolved Problems in Number Theory, 2nd ed. 1994; [3] Guy, Some unsolved problems, 1971;
[12] Yamamoto, Mem. Fac. Sci. Kyushu Univ. Ser. A 19 (1965), 37-47.)

Lemma 2, p. 188, on which Theorem 1 rests (exact): "The equations (3) n^2 = 4(cs − b*)b*r − s and
(4) n^2 s = 4(cs − b*)b*r − 1 have no solutions in positive integers b*, c, n, r, s." The first line of
the proof of Theorem 1 (p. 189): "It is clearly sufficient to prove the theorem for m = 4."

## What this does and does not say about m = 5

- **Theorem 1 does not cover m = 5.** Its hypothesis is m ≡ 0 mod 4. The quadratic-residue obstruction is
  proved only for 4 | m. (It cannot hold verbatim for m = 5: b = 4 is a quadratic residue mod a = 5, and
  5/(5x+4) = 1/(x+1) + 1/(2(x+1)(5x+4)) + 1/(2(x+1)(5x+4)) is an identity of the form (2). This example is
  my remark, not in the paper.)
- **Theorem 2 covers m = 5 exactly when b = 1** (5 > 3b > 0 forces b = 1), for every a > 0, with no
  coprimality or residue hypothesis: there are no F1, F2, F3 in Z[x] with positive leading coefficients and
  5/(ax + 1) = 1/F1(x) + 1/F2(x) + 1/F3(x).
- Inference (mine, one line, not stated in the paper): an identity for another representative of the same
  class, 5/(ax + 1 + ja) = Σ 1/G_i(x), would give the identity for b = 1 by the substitution x → x − j,
  which keeps integer coefficients and positive leading coefficients. So Theorem 2 excludes an identity of
  the form (2) for the class 1 mod a, for every a.
- The hypotheses are: coefficients in Z (not merely integer-valued rational polynomials) and positive
  leading coefficients; one variable x; the identity is one of rational functions.

## What it means for the problem

Kills one route for the class n ≡ 1: no finite family of one-parameter polynomial identities with integer
coefficients covers a residue class containing 1, whatever the modulus (in particular 1 mod 278460). It
does **not** show that classes b mod a with b a non-trivial quadratic residue are out of reach for m = 5.
