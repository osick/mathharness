# Schinzel 2000: no polynomial identity m/(ax+b) = 1/F1 + 1/F2 + 1/F3 when m > 3b > 0

**Citation.** A. Schinzel, *On sums of three unit fractions with polynomial denominators*,
Functiones et Approximatio Commentarii Mathematici **28** (2000), 187-194.
DOI 10.7169/facm/1538186694. MR1824003. Zbl 0974.11015. Dedicated to W. Staś. Received 4 April 2000.

**Read:** in full (all 8 pages), 2026-11-21.

**Files.**
- The paper (scan, 8 pages): `refs/src/schinzel-2000/pdf/schinzel-2000-three-unit-fractions-polynomial-denominators.pdf`
  (Project Euclid's open-access PDF, taken from the Internet Archive copy of 2023-11-24:
  `http://web.archive.org/web/20231124072156id_/https://projecteuclid.org/journals/functiones-et-approximatio-commentarii-mathematici/volume-28/issue-none/On-sums-of-three-unit-fractions-with-polynomial-denominators/10.7169/facm/1538186694.pdf`;
  Project Euclid itself refuses automated clients).
- Project Euclid record with the abstract (text): `refs/src/schinzel-2000/wayback-landing-2020.txt`
- zbMATH review by C. Elsholtz (JSON): `refs/src/schinzel-2000/zbmath-api.json`
- **This file is the text copy**: the PDF is a scan without a usable text layer here (no `pdftotext` on this
  machine), so the passages below are typed from the page images. Compare them with the PDF.

## The statements (verbatim, typed from pp. 187-188)

Page 187, introduction:

> A well known conjecture of Erdös and Straus [2] asserts that for every integer n > 1 the equation
> 4/n = 1/x_1 + 1/x_2 + 1/x_3
> is solvable in positive integers x_1, x_2, x_3. Sierpiński [10] has made an analogous conjecture concerning 5/n
> and the writer has conjectured that for every positive integer m the equation
> m/n = 1/x_1 + 1/x_2 + 1/x_3    (1)
> is solvable in positive integers x_1, x_2, x_3 for all integers n > n_0(m) (see [10], p. 25). For m ≤ 12 one
> knows many identities
> m/(ax + b) = 1/F_1(x) + 1/F_2(x) + 1/F_3(x),    (2)
> where a, b are integers, a > 0 and F_i are polynomials with integral coefficients and the leading
> coefficients positive, see [1], [5], [7], [8], [11], Section 28.5. It could seem that a proof of solvability
> of (2) for a fixed m and n > n_0(m) could be obtained by producing a finite set of identities of the form (2)
> with a fixed a and b running through the set of all residues mod a. The theorems given below show that this
> is impossible.

(The words "solvability of (2)" are as printed; equation (1) is meant.)

Page 188:

> **Theorem 1.** Let a, b be integers, a > 0, (a, b) = 1. If b is a quadratic residue mod a, then there are no
> polynomials F_1, F_2, F_3 in Z[x] with the leading coefficients positive, satisfying (2) with m ≡ 0 mod 4.

> **Theorem 2.** Let m, a, b be integers, a > 0, m > 3b > 0. There are no polynomials F_1, F_2, F_3 in Z[x]
> with the leading coefficients positive, satisfying (2).

> Theorem 1 in the crucial case m = 4 has been quoted in the book [4] (earlier inaccurately in [3]), but the
> proof has not been published before. The theorem is closely related to a result of Yamamoto [12] and the
> crucial lemma is a consequence of his work. Possibly, Theorem 2 can be generalized as follows. Let k, m, a, b
> be positive integers, m > kb. There are no polynomials F_1, F_2, ..., F_k in Z[x] with the leading
> coefficients positive such that
> m/(ax + b) = sum_{i=1}^{k} 1/F_i(x).
> Note that by a theorem of Sander [9] the above equation has only finitely many solutions in polynomials F_i
> for fixed a, b, m and k.

Pages 190-191, the first step of the proof of Theorem 2:

> **Proof of Theorem 2.** If F_i(0) ≠ 0 for all i it follows from (2) on substituting x = 0 that
> m/b = sum_{i=1}^{3} 1/F_i(0) ≤ 3,
> contrary to the assumption m > 3b.

The rest of the proof (pp. 191-194) treats the cases where one, two or three of the F_i vanish at 0, by
limits x → 0 and x → ∞ and by the cases (12)-(16) and subcases (i)-(iv).

References of the paper that matter here (p. 194, verbatim):

> [5] E. Kiss, Remarques relatives à la représentation des fractions subunitaires en somme des fractions ayant
> le numérateur égal à l'unité (Romanian), Acad. R.P. Romîne Fil. Cluj Stud. Cerc. Mat. 11 (1960), 319-323.
> [8] G. Palamà, Su di una congettura di Sierpiński relativa alla possibilità in numeri naturali della
> 5/n = 1/x_1 + 1/x_2 + 1/x_3, Boll. Un. Mat. Ital. (3) 13 (1958), 65-72.
> [10] W. Sierpiński, Sur les décompositions de nombres rationnels en fractions primaires, Mathesis 65 (1956),
> 16-32, see also Oeuvres choisies, T. I, 169-184, Varsovie 1974.
> [11] B. M. Stewart, Theory of Numbers. Second Edition, The Macmillan Company 1964.
> [12] K. Yamamoto, On the diophantine equation 4/n = 1/x + 1/y + 1/z, Mem. Fac. Sci. Kyushu Univ. Ser. A 19
> (1965), 37-47.

## Hypotheses, spelled out

- Both theorems are about ONE variable x, n = ax + b, with a, b integers, a > 0, and F_1, F_2, F_3 in Z[x]
  (integer coefficients) with positive leading coefficients, the identity (2) holding as an identity of
  rational functions.
- Theorem 1 needs m ≡ 0 (mod 4), (a, b) = 1 and b a quadratic residue mod a. **It says nothing for m = 5.**
- Theorem 2 needs only m > 3b > 0. No coprimality, no quadratic residue condition. **For m = 5 the hypothesis
  5 > 3b > 0 holds exactly for b = 1.** So: for every integer a > 0 there are no F_1, F_2, F_3 in Z[x] with
  positive leading coefficients and 5/(ax + 1) = 1/F_1(x) + 1/F_2(x) + 1/F_3(x).

## What it means for this project (the scout's reading, not in the source)

- It is the published form of the project's theorem "No polynomial identity covers a residue class that
  contains 1" (`blueprint/identity-obstruction.md`, part (b)) and of the bullet in
  `blueprint/residual-class.md` "a finite list of such identities always leaves a class containing 1":
  Theorem 2 with m = 5 and b = 1. The two differ in the class of polynomials (Schinzel: integer coefficients,
  positive leading coefficients; the project: rational coefficients, positive integer values at all large
  integers - the next item passes between them) and in the proof (Schinzel: the values and limits at x = 0
  and at infinity, by cases; the project: the largest real root of xyz). Schinzel's theorem is for every
  numerator m and every residue b with m > 3b > 0; the project's part (a) (an identity has no exceptions
  among the positive members of its class) is not stated in Schinzel's paper.
- Passage from Z[x] to polynomials that only take integer values (rational coefficients), which the source
  does not state: if x(k), y(k), z(k) in Q[k] take positive integer values for all large integers k and
  5/(Wk + 1) = 1/x(k) + 1/y(k) + 1/z(k), then they are integer-valued on all of Z, and with D = d! (d the
  largest degree) the polynomials x(Dk'), y(Dk'), z(Dk') lie in Z[k'] (the constant terms are the integers
  x(0), y(0), z(0); the coefficient of k^j times D^j is an integer), with positive leading coefficients. This
  is an identity (2) with m = 5, a = WD, b = 1, which Theorem 2 forbids. A residue rho = 1 + Wt instead of 1 is
  reduced to this by the shift k -> k - t. This two-line reduction should be written and reviewed as a
  statement of its own if it is used.
- What Theorem 2 does NOT forbid: identities for classes rho mod W with rho not ≡ 1 (mod W), including
  subclasses of "1 mod 278460" modulo a larger modulus, which is how the project proceeds. For m = 5 no
  analogue of Theorem 1 (a quadratic-residue obstruction) is stated anywhere in this paper.
- Consequence for the score: with L the least common multiple of the moduli of any finite set of polynomial
  identities, the class of 1 mod L is not covered; it contains infinitely many primes (Dirichlet). The share of
  the primes reachable by identities is always below 1.
