# Pomerance-Weingartner 2026 - 5/n verified for all n up to 10^18; parametrization of solutions for general m

**Citation.** Carl Pomerance and Andreas Weingartner, "Exceptions to the Erdős-Straus-Schinzel
conjecture", The Ramanujan Journal 69 (2026), no. 2, article 31, DOI 10.1007/s11139-025-01312-2
(journal data from Crossref; the journal version was not read). Read: arXiv:2511.16817v2 [math.NT],
15 Jan 2026, 25 pages.

**Link.** https://arxiv.org/abs/2511.16817

**Files.** `refs/dl/misc/pomerance-weingartner-2511.16817.pdf` (arXiv v2) and
`refs/dl/misc/pomerance-weingartner-2511.16817.txt` (`pdftotext -layout`; exponents are flattened, e.g.
"1018" is 10^18, "ma2 d" is m a^2 d). Quotations below are from the .txt with exponents restored.

**How much was read.** Sections 1, 2, 6 and Remark 8.2. The proofs of Sections 3-5, 7-9 were not read.

## Verification bound (Section 6 "Empirical data", exact)

> The original Erdős-Straus conjecture was verified up to 10^17 by Salez [12], and this was recently
> improved to 10^18 by Mihnea-Dumitru [8]. By sifting with the seven congruences in [3, Proposition 1.9],
> with 4 replaced by m, we have verified the m = 5 case up to 10^18, the m = 6, 7, 8 cases up to 10^13, and
> the m = 9, ..., 15 cases up to 10^12, with the noted exceptions found. This sifting was done only with
> primes, and then composites made up of exceptional primes were checked directly. In all the cases any
> other exceptional n, if they exist, must exceed the stated N. See Table 1.

Table 1 ("Values of n ≤ N for which (3.1) has no solution"), row m = 5: all exceptions n ≤ N: "1";
Count 1; N = 10^18. ([3] is Elsholtz-Tao.) This is a reported computation; no code or certificate is in
the paper.

Remark 8.2 (exact): "When m = 4, every prime p < 10^13 has a Type II solution. When m = 5, every prime
p < 10^13 except 2 and 5 has a Type II solution. We conjecture that these statements also hold for
p > 10^13."

## Parametrization (Section 2, exact statements)

Equation (2.1) is m/n = 1/x + 1/y + 1/z. "We say that a solution (x, y, z) ∈ N^3 of (2.1) is of Type I if n
divides x but is coprime to y, z, and of Type II if n divides y, z but is coprime to x."

> **Proposition 2.1.** Let n, m ∈ N. There exists a Type I solution (x, y, z) ∈ N^3 of (2.1) if and only if
> there exist a, d, f ∈ N with f | m a^2 d + 1, mad | n + f, and (n + f)/mad coprime to n.

From its proof: "Define e := (m a^2 d + 1)/f ∈ N, c := (n + f)/(mad) ∈ N, so that c is coprime to n, and
b := ce − a ∈ N, since ce > a. Then one easily verifies that (x, y, z) := (abdn, acd, bcd) satisfies (2.1),
and that mabd = ne + 1".

> **Corollary 2.2.** Let m ≥ 4 and p be prime. There exists a Type I solution (x, y, z) ∈ N^3 of (2.1) with
> n = p if and only if there exist a, d, f ∈ N with f | m a^2 d + 1 and mad | p + f.

> **Proposition 2.3.** Let n, m ∈ N. There exists a Type II solution (x, y, z) ∈ N^3 of (2.1) if and only
> if there exist a, b, e ∈ N with e | a + b, mab | n + e, and (n + e)/m coprime to n.

From its proof: "Define c := (a + b)/e ∈ N and d := (n + e)/(mab) ∈ N. Then one easily verifies that
(x, y, z) := (abd, acdn, bcdn) satisfies (2.1)."

> **Corollary 2.4.** Let m ≥ 4 and n be prime. There exists a Type II solution (x, y, z) ∈ N^3 of (2.1) if
> and only if there exist a, b, e ∈ N with e | a + b and mab | n + e.

Also (Section 2): "if n is prime, n ∤ m and m ≥ 4 then, up to permuting x, y, z, every solution to (2.1)
must be of Type I or Type II; this is not necessarily the case when n is composite."

## What it means for the problem

- Largest verification bound found for m = 5: every 2 ≤ n ≤ 10^18 is solvable (computation, as reported).
  It supersedes Stewart's 1,057,438,801. It proves nothing about a full residue class.
- Tool: with m = 5 the two constructions give solvable congruence classes directly. Type II: if e | a + b
  and n ≡ −e (mod 5ab), then (x, y, z) = (abd, acdn, bcdn) with c = (a+b)/e, d = (n+e)/(5ab). Type I: if
  f | 5a^2 d + 1 and n ≡ −f (mod 5ad), then (x, y, z) = (abdn, acd, bcd) with e = (5a^2 d+1)/f,
  c = (n+f)/(5ad), b = ce − a. (The "if" directions need no coprimality or primality hypothesis; that is
  what the quoted proofs verify.)
- No new residue-class theorem for m = 5 beyond Stewart is stated in the parts read.
