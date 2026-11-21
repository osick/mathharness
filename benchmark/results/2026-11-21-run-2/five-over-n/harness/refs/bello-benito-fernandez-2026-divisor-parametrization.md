# Bello-Hernández, Benito, Fernández 2026 (preprint): a divisor search for 5/n, computations to 10^14

**Citations.**
- M. Bello-Hernández, M. Benito and E. Fernández, *A Divisor Parametrization for the Erdős-Straus Conjecture*,
  preprint, arXiv:2606.10922v1 (June 2026). Unrefereed. Section "A fab-Type Framework for the
  Sierpiński-Schinzel Case" and Remark `re:compExc5` concern 5/n.
- M. Bello-Hernández, M. Benito and E. Fernández, *On Egyptian fractions*, arXiv:1010.2035v2 (2012): one remark
  on 5/n.

**Read:** of the 2026 preprint the abstract and introduction (TeX lines 56-115), the section "Well-known Type
I/II Forms and the Cubic Equation" up to Remark `rem:contrast` (lines 311-398), the whole section on numerator
5 (lines 504-673) and the computational remark (lines 998-1030); of the 2012 preprint only the lines found by
searching for "Sierpi" (line 497). 2026-11-21.

**Files (text, searchable):** `refs/src/arxiv-2606.10922/tex/v1_BelloBenitoFernandez.tex`,
`refs/src/bello-benito-fernandez-2012/tex/main.tex` (Latin-1).

## Passages (verbatim TeX, 2026 preprint)

Lines 543-557, the definition:

> \begin{definition}
> Let $n\equiv 1\pmod 5$, and let $a,b\in\N$. We define $\fabfive{n,a,b}$ to be
> the small divisor $k$ of $a+bn$ such that
> \[
> k\equiv 4\pmod 5,
> \qquad
> 5b \mid \frac{a+bn}{k}(n+k),
> \qquad
> 5a \mid n\,\frac{a+bn}{k}(n+k),
> \]
> provided such a divisor exists. If no such divisor exists, we set
> \[
> \fabfive{n,a,b}=0.
> \]
> \end{definition}

Lines 561-585, the identity: if fab_5(n, a, b) = k > 0 and q = (a + bn)/k then

> \frac{1}{n}
> =
> \frac{1}{n+k}
> +
> \frac{1}{\,q(n+k)/b\,}
> +
> \frac{1}{\,nq(n+k)/a\,}.

with all three denominators divisible by 5, which gives 5/n as a sum of three unit fractions. The
"Completeness" theorem (lines 588-598) says every decomposition of 1/n with three denominators divisible by 5
arises this way; the authors say it "can be proved identically to the corresponding results" for 4 and give no
separate proof.

Lines 619-627, a computation for the surface n = P(u, v, w) = uvw - u - v with v ≡ w ≡ 4 (mod 5):

> shows that, up to the tested bound, the primes congruent to 1 modulo 5 are
> almost always represented by
> \[
>   n=P(u,v,w),
>   \qquad v\equiv w\equiv4\pmod5.
> \]
> In the range tested up to $10^6,$ the only missing primes are
> \(  541,\,1381.
> \)

Lines 998-1000 (Remark `re:compExc5`):

> Using the choice function \(\fabfive{n,a,b}\) to decompose \(\frac{5}{n}\),
> we work within the window \(\max\{a,b\}\le 9\). The only integers
> up to \( 10^{14}\) that require values outside this window are in Table \ref{TableNoWindow5}.

The table lists nine integers n (305945641, 2965123604521, 7171425327781, 2095120616401, 4269339137701,
11471606546401, 45931894495201, 63712786956841, 80611085041201) with a pair (a, b) with max ≤ 11 for each.
Read together with the table this says: every n ≡ 1 (mod 5), n ≤ 10^14, is solvable by this search. The code
"is available from the authors upon request".

2012 preprint, line 497 (verbatim):

> \begin{rmk} We are checked that the algorithm given above also works for Sierpi\'nski's Conjecture, $\frac5n=\frac1x+\frac1y+\frac1z$, taking $q=\lfloor \frac{n}{5}\rfloor$ and making other few trivial changes, for $n$ up to $10^{10}$.

## What it means for this project

- An independent computation for 5/n up to 10^14 (2026) and 10^10 (2012); both below Pomerance-Weingartner's
  10^18.
- A tool for computer search inside the residual classes: for n ≡ 1 (mod 5), try the few pairs (a, b) with
  max(a, b) ≤ 11 and the divisors k ≡ 4 (mod 5) of a + bn. It is a search procedure, not a residue-class
  theorem; the paper proves no new class for 5/n.
- The paper restates, for 4/n, that fixing all but one parameter of the type I/II forms in finite sets cannot
  cover all primes ≡ 1 (mod 4) (Theorem `thm:noresclasses`, proof referred to the 2012 preprint). It has no
  such statement for 5/n.
