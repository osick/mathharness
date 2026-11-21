# Pomerance-Weingartner 2026: 5/n verified up to 10^18; Type I / Type II criteria for general numerator m

**Citation.** Carl Pomerance and Andreas Weingartner, *Exceptions to the Erdős-Straus-Schinzel conjecture*,
The Ramanujan Journal **69** (2026), no. 2, article 31 (published 14 January 2026; volume data from Crossref,
`refs/src/pomerance-weingartner-2025/crossref.json`). DOI 10.1007/s11139-025-01312-2.
arXiv:2511.16817 (v1 20 Nov 2025, v2 15 Jan 2026), 25 pages.

**Read:** the arXiv TeX source (latest version, fetched 2026-11-21): sections 1 (Introduction), 2 (Some basic
thoughts), 5 (The general case), 6 (Empirical data), 10 (Some final thoughts) and the bibliography in full;
the statements and remarks at the start of section 8; the proofs in sections 3, 4, 7, 8, 9 not read. I did not
see the journal's typeset version; the numbers "Theorem 1.3", "Proposition 2.1" etc. below are computed from
the TeX (one counter per section, shared by theorems, lemmas, propositions, corollaries, remarks) and agree
with how arXiv:2611.14167 cites the paper ("[PW, Theorem 1.3]", "[PW, Theorem 3.1]").

**File (text, searchable):** `refs/src/pomerance-weingartner-2025/tex/ESS-ExceptionsV9.tex`
(the quotations below are verbatim TeX from this file; line numbers refer to it).

## 1. Numerical verification for numerator 5 (section 6 "Empirical data", lines 593-634)

> The original Erd\H os--Straus conjecture was verified up to $10^{17}$ by
> Salez \cite{S}, and this was recently improved to $10^{18} $ by Mihnea--Dumitru \cite{MD}.
> By sifting with the seven congruences in \cite[Proposition 1.9]{ET},
> with 4 replaced by $m$,
> we have verified the $m=5$ case up to $10^{18}$, the $m=6, 7, 8$ cases up to $10^{13}$,
> and the $m=9,\dots,15$ cases up to $10^{12}$, with the noted exceptions found.
> This sifting was done only with primes, and then composites made up of exceptional primes
> were checked directly.
> In all the cases any other exceptional $n$, if they exist, must exceed the stated $N$.
> See Table 1.

Table 1 (caption: "Values of $n\le N$ for which \eqref{ESSp} has no solution."), the row for m = 5:

> $5$ & $1$ & 1 & $10^{18}$ \\ \hline

(columns: m; all exceptions n ≤ N; count; N). So: for every n with 2 ≤ n ≤ 10^18, 5/n is a sum of three unit
fractions. This is a reported computation; the paper gives no code, data or certificate.

Remark 8.2 (after Proposition 8.1; lines 998-1002):

> When $m=4$, every prime $p < 10^{13}$ has a Type II solution.
> When $m=5$,  every prime $p < 10^{13}$ except $2$ and $5$ has a Type II solution.
> We conjecture that these statements also hold for $p>10^{13}$.

## 2. Type I and Type II solutions for general m (section 2, lines 169-298)

Here \eqref{ESSn} is the equation m/n = 1/x + 1/y + 1/z. Definitions (verbatim): "We say that a solution
$(x,y,z) \in \mathbb{N}^3$ of \eqref{ESSn} is of Type I if $n$ divides $x$ but is coprime to $y,z$, and
of Type II if $n$ divides $y,z$ but is coprime to $x$. Note that if $n$ is prime, $n \nmid m$ and $m\ge 4$
then, up to permuting $x,y,z$, every solution to \eqref{ESSn} must be of Type I or Type II; this is not
necessarily the case when $n$ is composite."

> \begin{prop}\label{proptype1par}
> Let $n,m \in \mathbb{N}$. There exists a Type I solution $(x,y,z)\in \mathbb{N}^3$ of \eqref{ESSn} if and only if
> there exist $a, d, f \in \mathbb{N}$ with $f\mid ma^2d+1$, $mad\mid n+f$, and $(n+f)/mad$ coprime to $n$.
> \end{prop}

(Proposition 2.1. In the proof: with e := (ma^2d+1)/f, c := (n+f)/(mad), b := ce - a, the triple
(x, y, z) := (abdn, acd, bcd) satisfies m/n = 1/x + 1/y + 1/z.)

> \begin{corollary}
> \label{corI}
> Let $m\ge 4$ and $p$ be prime.
> There exists a Type I solution $(x,y,z)\in \mathbb{N}^3$ of \eqref{ESSn} with $n=p$ if and only if
> there exist $a, d, f \in \mathbb{N}$ with $f\mid ma^2d+1$ and $mad\mid p+f$.
> \end{corollary}

(Corollary 2.2.)

> \begin{prop}\label{proptype2par}
> Let $n,m \in \mathbb{N}$. There exists a Type II solution $(x,y,z)\in \mathbb{N}^3$ of \eqref{ESSn} if and only if
> there exist $a,b,e \in \mathbb{N}$ with $e\mid a+b$, $mab\mid n+e$, and $(n+e)/m$ coprime to $n$.
> \end{prop}

(Proposition 2.3. In the proof: with c := (a+b)/e, d := (n+e)/(mab), the triple (x, y, z) := (abd, acdn, bcdn)
satisfies the equation.)

> \begin{corollary}
> \label{corII}
> Let $m\ge 4$ and $n$ be prime.
> There exists a Type II solution $(x,y,z)\in \mathbb{N}^3$ of \eqref{ESSn} if and only if
> there exist $a,b,e \in \mathbb{N}$ with $e\mid a+b$ and $mab\mid n+e$.
> \end{corollary}

(Corollary 2.4.) The authors say these "follow the ideas in \cite[Section 2]{ET}, where the case $m=4$ is
treated. Also, see Aigner \cite{A} and Nakayama \cite{N}."

## 3. Exceptional sets (section 1)

> \begin{theorem}
> \label{th-v}
> There is an absolute positive constant $C$ such that for each pair $m,N$ with
> $4\le m \le \log^2 N$ the number of $n\le N$ with $m/n$ not the sum of $3$
> unit fractions is at most $N/\exp(C\log^{2/3}(N)/\varphi(m)^{1/3})$.
> \end{theorem}

(Theorem 1.3; "Exploiting the large sieve, the proof is largely derivative of Vaughan's theorem in \cite{V}.")
On Vaughan, lines 103-104: "In 1970, Vaughan \cite{V} gave the upper bound $N/\exp(c\log^{2/3}\kern-2pt N)$ for
a positive constant $c$."

The lower-bound results say nothing for m = 5: Theorem 1.1 is for m ≥ m(ε); Theorem 1.2 needs
m ≥ 6.52 * 10^9; Theorem 3.1 is stated for m ≥ 8; Proposition 8.1 ("For every natural number $m\ge 6$, there
exists a prime $p>m^2$, for which \eqref{ESSp} has no Type II solution") starts at m = 6.

## What it means for this project

- **The largest verified bound for 5/n that I found: 10^18** (replaces 1057438801). A counterexample, if any,
  exceeds 10^18.
- For m = 5 and prime n, Corollaries 2.2 and 2.4 are the complete list of ways to be solvable:
  n ≡ -f (mod 5ad) with f | 5a^2 d + 1 (Type I), or n ≡ -e (mod 5ab) with e | a + b (Type II). The
  constructions in the proofs of Propositions 2.1 and 2.3 work for every n (the coprimality conditions are only
  needed to call the solution "Type I/II"), so each such congruence is a residue-class result in the project's
  sense. These are the project's two solution types.
- "the seven congruences in [ET, Proposition 1.9], with 4 replaced by m" are what the authors sieve with: the
  project's "seven families" are, in all likelihood, these (see `refs/elsholtz-tao-2013-counting-solutions.md`).
- Remark 8.2 is evidence (a computation up to 10^13, and a conjecture) that for m = 5 Type II alone always
  suffices for primes p other than 2 and 5.
