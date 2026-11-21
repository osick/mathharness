# Yamamoto 1965: the quadratic-residue obstruction is "peculiar to the numerator 4"

**Citation.** Koichi Yamamoto, *On the Diophantine equation 4/n = 1/x + 1/y + 1/z*, Memoirs of the Faculty of
Science, Kyushu University, Series A **19** (1965), no. 1, 37-47. DOI 10.2206/kyushumfs.19.37. Zbl 0199.08605.
Open access on J-STAGE: https://www.jstage.jst.go.jp/article/kyushumfs/19/1/19_1_37/_pdf

**Read:** pp. 37-41 (introduction, section 1, section 2 up to Theorem 2), 2026-11-21. Pages 42-47 not read.

**Files.**
- The paper (scan): `refs/src/yamamoto-1965/yamamoto-1965-diophantine-equation-4n.pdf`
- zbMATH review by A. Aigner (German, JSON): `refs/src/yamamoto-1965/zbmath-api.json`
- This file is the text copy; passages typed from the page images.

## Passages (verbatim)

Page 37, introduction ((★) is the equation 4/n = 1/x + 1/y + 1/z):

> It is interesting to note a connection of the Diophantine equation (★) and the theory of quadratic number
> fields, in particular, of the Kronecker symbol (§ 2 below). This connection is peculiar to the numerator 4 at
> the left-hand side member of (★), and if we replace this by 5, 6, ···, the connection seems to be less
> apparent.

Page 39, Theorem 1 (the braces {r/m} denote the set of positive odd numbers x with x ≡ r (mod m)):

> THEOREM 1. The Diophantine equation (★) for n = p, p being an odd prime has a solution if and only if p
> belongs to the union S of the system Σ of coverings {r/m} of N_2, where the system Σ consists of
> (3) { (-b/a) / q } with q + 1 ≡ 0 (mod 4ab),
> (4) { -s / (4abq) } with s ≡ q (mod 4ab), s ≡ b/a (mod q),
> (5) { -s / (4ab) } with s | a + b,
> (6) { (-1/s) / (4ab) } with s | a + b,
> for some positive integers a, b, q, s.
> Actually, the union S does not cover any perfect square (Theorem 2).

Page 41:

> LEMMA 4. For a "significant" (i.e., nonempty) covering {r/m} in the system Σ we have (r/m) = -1.

(the symbol on the right is the Kronecker symbol)

> THEOREM 2. The union S of the system Σ of coverings does not contain any perfect square.

## What it means for this project

- Schinzel 2000 says of his Theorem 1 (no polynomial identity for a quadratic residue class when 4 | m) that
  "the crucial lemma is a consequence of" this work. Yamamoto himself states that the link with quadratic
  residues is special to the numerator 4.
- So the literature offers no quadratic-residue obstruction for 5/n; this agrees with the project's finding
  that classes of squares (4 mod 9, quadratic residues mod 19 and 23) are covered by identities.
