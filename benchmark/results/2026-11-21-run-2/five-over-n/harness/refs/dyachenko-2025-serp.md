# Dyachenko 2025 (preprint): parametrisations for 5/P, P prime ≡ 1 (mod 5); no new class, no bound

**Citation.** E. Dyachenko, *Parametric Algorithms for the 5-Modular Analog of ES (Sierpiński): Structure of
Solutions, Parameterization, and Constructive Proofs (SERP)*, preprint, arXiv:2511.17716 (November 2025; the
latest version on 2026-11-21 was fetched, its source file is named `serp_eng_arxiv_v2.tex`). Unrefereed.

**Read:** the TeX source in full, 2026-11-21.

**File (text, searchable):** `refs/src/arxiv-2511.17716/tex/serp_eng_arxiv_v2.tex`

## What it contains

- The two solution types for prime P (lines 259-337): "ED1" (one denominator divisible by P): with
  5c - 1 = γP, (γA - c)(γB - c) = c^2; "ED2" (two denominators divisible by P): (5b - 1)(5c - 1) = 5Pδ + 1
  with δ | bc, A = bc/δ, B = bP, C = cP. These are the usual Type I / Type II parametrisations.
- Explicit identities for P ≡ 2, 3, 4 (mod 5) (lines 157-172).
- No residue-class theorem beyond that, no verified bound. The paper's own conclusion (lines 768-772,
  verbatim):

> \item \textbf{General case.} For an infinite set of primes $P$, a constructive proof of the existence of solutions has not been obtained in the present work. Sections of Appendix~D, which use Dirichlet’s theorem and the mechanism of finite coverings, formulate conditional results depending on the validity of the hypothesis of finite covering of parameters.

  The abstract says "A strict complexity guarantee for all primes remains conditional and depends on the finite
  covering hypothesis."

## What it means for this project

Nothing to cite. A "finite covering hypothesis" for the class P ≡ 1 (mod 5) by polynomial identities cannot
hold as it stands: by Schinzel 2000, Theorem 2 (`refs/schinzel-2000-polynomial-denominators.md`), no identity
covers a class containing 1.
